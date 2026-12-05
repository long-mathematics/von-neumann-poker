#!/usr/bin/env python3
"""Search unrestricted pure strategies for one equilibrium witness per deck size.

Requires Python 3.10+, NumPy and SciPy.  Gurobi is optional.  The MILP uses
integer-scaled coefficients, prefix counts, and primal/dual bounds; it has no
big-M constants and does not assume any threshold shape.  A positive answer is
accepted only after checking every unilateral deviation with exact integers.
Solver-reported infeasibility is numerical evidence, not an exact certificate.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
from fractions import Fraction
import json
from math import isfinite, lcm
from pathlib import Path
import sys
import time
import warnings

import numpy as np
from scipy import sparse


P1_NAMES = ("check", "bet_fold", "bet_call")
P2_NAMES = ("fold", "call", "raise")
EVIDENCE_NOTE = (
    "Positive profiles are verified by exact integer payoff comparisons. "
    "Solver-reported infeasibility is not an independently checked exact "
    "infeasibility certificate. No all-deck-size theorem follows from a sweep."
)


@dataclass
class ModelData:
    n: int
    scale: int
    bet: int
    raise_amount: int
    matrix: sparse.csr_matrix
    row_lower: np.ndarray
    row_upper: np.ndarray
    lower: np.ndarray
    upper: np.ndarray
    names: list[str]
    row_names: list[str]

    @property
    def binary_count(self) -> int:
        return 6 * self.n


def scaled_stakes(bet: Fraction, raise_amount: Fraction) -> tuple[int, int, int]:
    scale = lcm(bet.denominator, raise_amount.denominator)
    return scale, int(scale * bet), int(scale * raise_amount)


def build_model(n: int, bet: Fraction, raise_amount: Fraction) -> ModelData:
    """Complete pure-equilibrium feasibility model, with O(n) nonzeros.

    Variable blocks: x (3n), y (3n), l (n), u (n), prefix_x (3n),
    prefix_y (3n).  x,y are one-hot plans at each private card.  Prefixes
    are inclusive.  All payoffs are totals over distinct ordered deals.
    """
    scale, b, r = scaled_stakes(bet, raise_amount)
    s1, s2 = scale + b, scale + b + r
    if 2 * s2 * n > 2**53:
        raise ValueError("The scaled instance exceeds safe exact integer storage in float64; use smaller rational denominators or a dedicated exact backend.")
    # A[(i,p),(j,q)] = F[p,q]*(i != j) + S[p,q]*sign(i-j).
    F = ((0, 0, 0), (scale, 0, -s1), (scale, 0, 0))
    S = ((scale, scale, scale), (0, s1, 0), (0, s1, s2))
    x = lambda i, p: 3 * i + p
    y = lambda j, q: 3 * n + 3 * j + q
    ell = lambda j: 6 * n + j
    upper_pay = lambda i: 7 * n + i
    px = lambda i, p: 8 * n + 3 * i + p
    py = lambda j, q: 11 * n + 3 * j + q
    names = [f"x_{i+1}_{p}" for i in range(n) for p in P1_NAMES]
    names += [f"y_{j+1}_{q}" for j in range(n) for q in P2_NAMES]
    names += [f"lower_{j+1}" for j in range(n)]
    names += [f"upper_{i+1}" for i in range(n)]
    names += [f"px_{i+1}_{p}" for i in range(n) for p in P1_NAMES]
    names += [f"py_{j+1}_{q}" for j in range(n) for q in P2_NAMES]
    rr, cc, vv, lbs, ubs, row_names = [], [], [], [], [], []

    def add(name: str, terms: list[tuple[int, int]], lo: float, hi: float) -> None:
        combined: dict[int, int] = {}
        for column, coefficient in terms:
            combined[column] = combined.get(column, 0) + coefficient
        row = len(lbs)
        for column, coefficient in combined.items():
            if coefficient:
                rr.append(row)
                cc.append(column)
                vv.append(coefficient)
        lbs.append(lo)
        ubs.append(hi)
        row_names.append(name)

    for i in range(n):
        add(f"one_x_{i+1}", [(x(i, p), 1) for p in range(3)], 1, 1)
        add(f"one_y_{i+1}", [(y(i, q), 1) for q in range(3)], 1, 1)
        for p in range(3):
            terms = [(px(i, p), 1), (x(i, p), -1)]
            if i:
                terms.append((px(i - 1, p), -1))
            add(f"prefix_x_{i+1}_{p}", terms, 0, 0)
        for q in range(3):
            terms = [(py(i, q), 1), (y(i, q), -1)]
            if i:
                terms.append((py(i - 1, q), -1))
            add(f"prefix_y_{i+1}_{q}", terms, 0, 0)

    for j in range(n):
        for q in range(3):
            terms = [(ell(j), 1)]
            for p in range(3):
                f, s = F[p][q], S[p][q]
                terms += [(px(n - 1, p), -(f + s)), (x(j, p), f + s)]
                if j:
                    terms.append((px(j - 1, p), 2 * s))
            add(f"lower_bound_{j+1}_{q}", terms, -np.inf, 0)
    for i in range(n):
        for p in range(3):
            terms = [(upper_pay(i), -1)]
            for q in range(3):
                f, s = F[p][q], S[p][q]
                terms += [(py(n - 1, q), f - s), (y(i, q), -(f - s))]
                if i:
                    terms.append((py(i - 1, q), 2 * s))
            add(f"upper_bound_{i+1}_{p}", terms, -np.inf, 0)
    add("zero_duality_gap", [(upper_pay(i), 1) for i in range(n)] + [(ell(j), -1) for j in range(n)], -np.inf, 0)
    matrix = sparse.coo_matrix((np.asarray(vv, dtype=float), (rr, cc)), shape=(len(lbs), 14 * n)).tocsr()
    bound = s2 * (n - 1)
    lower = np.r_[np.zeros(6 * n), np.full(2 * n, -bound), np.zeros(6 * n)]
    upper = np.r_[np.ones(6 * n), np.full(2 * n, bound), np.full(6 * n, n)]
    return ModelData(n, scale, b, r, matrix, np.asarray(lbs), np.asarray(ubs), lower, upper, names, row_names)


def export_lp(data: ModelData, path: Path) -> None:
    """Write a portable CPLEX LP file, without needing a commercial license."""
    path.parent.mkdir(parents=True, exist_ok=True)

    def expression(row: int) -> str:
        start, end = data.matrix.indptr[row:row + 2]
        terms = []
        for column, coefficient in zip(data.matrix.indices[start:end], data.matrix.data[start:end]):
            c = int(coefficient)
            terms.append(f" {'+' if c > 0 else '-'} {abs(c)} {data.names[column]}")
        # LP continuation lines do not introduce new constraint names.
        return "\n    ".join("".join(terms[k:k + 4]) for k in range(0, len(terms), 4)) or " 0"

    with path.open("w", encoding="ascii") as stream:
        stream.write("\\ Pure-equilibrium feasibility; integer-scaled payoffs.\nMinimize\n obj: 0 x_1_check\nSubject To\n")
        for row, name in enumerate(data.row_names):
            lo, hi = data.row_lower[row], data.row_upper[row]
            if lo == hi:
                stream.write(f" {name}:{expression(row)} = {int(lo)}\n")
            else:
                if isfinite(lo):
                    stream.write(f" {name}_lo:{expression(row)} >= {int(lo)}\n")
                if isfinite(hi):
                    stream.write(f" {name}_hi:{expression(row)} <= {int(hi)}\n")
        stream.write("Bounds\n")
        for name, lo, hi in zip(data.names, data.lower, data.upper):
            stream.write(f" {int(lo)} <= {name} <= {int(hi)}\n")
        stream.write("Binaries\n")
        for name in data.names[:data.binary_count]:
            stream.write(f" {name}\n")
        stream.write("End\n")


def solve_highs(data: ModelData, time_limit: float, threads: int) -> tuple[dict, np.ndarray | None]:
    import scipy
    from scipy.optimize import Bounds, LinearConstraint, milp

    options = {"time_limit": time_limit, "mip_rel_gap": 0.0, "threads": threads}
    started = time.perf_counter()
    with warnings.catch_warnings():
        # SciPy forwards this supported HiGHS option, while warning that it is
        # not one of SciPy's own documented wrapper options.
        warnings.filterwarnings("ignore", message="Unrecognized options detected:.*threads.*")
        result = milp(
            np.zeros(len(data.names)),
            integrality=np.r_[np.ones(data.binary_count), np.zeros(len(data.names) - data.binary_count)],
            bounds=Bounds(data.lower, data.upper),
            constraints=LinearConstraint(data.matrix, data.row_lower, data.row_upper),
            options=options,
        )
    info = {
        "backend": "highs_via_scipy", "scipy_version": scipy.__version__,
        "solver_status_code": int(result.status), "solver_message": result.message,
        "solver_seconds": time.perf_counter() - started,
        "solver_reported_infeasible": bool(result.status == 2),
        "infeasibility_exactly_certified": False,
    }
    return info, result.x


def solve_gurobi(data: ModelData, time_limit: float, threads: int) -> tuple[dict, np.ndarray | None]:
    try:
        import gurobipy as gp
    except ImportError as exc:
        raise RuntimeError("--backend gurobi requires gurobipy and a usable Gurobi license; choose --backend highs otherwise.") from exc

    started = time.perf_counter()
    with gp.Model("pure_raise_equilibrium") as model:
        model.Params.OutputFlag = 0
        model.Params.TimeLimit = time_limit
        model.Params.Threads = threads
        model.Params.MIPGap = 0
        model.Params.FeasibilityTol = 1e-9
        model.Params.IntFeasTol = 1e-9
        variables = [model.addVar(lb=float(lo), ub=float(hi), vtype=gp.GRB.BINARY if j < data.binary_count else gp.GRB.CONTINUOUS, name=name)
                     for j, (name, lo, hi) in enumerate(zip(data.names, data.lower, data.upper))]
        model.update()
        for row, name in enumerate(data.row_names):
            start, end = data.matrix.indptr[row:row + 2]
            expression = gp.LinExpr(data.matrix.data[start:end].tolist(), [variables[j] for j in data.matrix.indices[start:end]])
            lo, hi = data.row_lower[row], data.row_upper[row]
            if lo == hi:
                model.addConstr(expression == float(lo), name=name)
            else:
                if isfinite(lo):
                    model.addConstr(expression >= float(lo), name=f"{name}_lo")
                if isfinite(hi):
                    model.addConstr(expression <= float(hi), name=f"{name}_hi")
        model.setObjective(0, gp.GRB.MINIMIZE)
        model.optimize()
        values = np.asarray([variable.X for variable in variables]) if model.SolCount else None
        info = {
            "backend": "gurobi", "gurobi_version": list(gp.gurobi.version()),
            "solver_status_code": int(model.Status),
            "solver_seconds": time.perf_counter() - started,
            "solver_reported_infeasible": bool(model.Status == gp.GRB.INFEASIBLE),
            "infeasibility_exactly_certified": False,
        }
    return info, values


def terminal_payoff(p: int, q: int, sign: int, one: int, bet: int, raise_amount: int) -> int:
    """Game rules, independent of the MILP coefficient construction."""
    if p == 0:
        return one * sign
    if q == 0:
        return one
    if q == 1:
        return (one + bet) * sign
    if p == 1:
        return -(one + bet)
    return (one + bet + raise_amount) * sign


def audit_profile(first: list[int], second: list[int], one: int, bet: int, raise_amount: int, direct: bool = False) -> dict:
    """Check all per-hand deviations exactly; mixing cannot improve on these.

    The default aggregates lower/higher opposing cards by plan, using Python
    integers and the terminal game rules. --direct-audit additionally enumerates
    every distinct ordered deal to cross-check this aggregation.
    """
    n = len(first)
    first_values = [[0] * 3 for _ in range(n)]
    second_values = [[0] * 3 for _ in range(n)]
    totals_x = [first.count(p) for p in range(3)]
    totals_y = [second.count(q) for q in range(3)]
    below_x, below_y = [0] * 3, [0] * 3
    for card in range(n):
        above_x = [totals_x[p] - below_x[p] - int(first[card] == p) for p in range(3)]
        above_y = [totals_y[q] - below_y[q] - int(second[card] == q) for q in range(3)]
        for p in range(3):
            first_values[card][p] = sum(
                below_y[q] * terminal_payoff(p, q, 1, one, bet, raise_amount)
                + above_y[q] * terminal_payoff(p, q, -1, one, bet, raise_amount)
                for q in range(3))
        for q in range(3):
            second_values[card][q] = sum(
                below_x[p] * terminal_payoff(p, q, -1, one, bet, raise_amount)
                + above_x[p] * terminal_payoff(p, q, 1, one, bet, raise_amount)
                for p in range(3))
        below_x[first[card]] += 1
        below_y[second[card]] += 1
    if direct:
        direct_x = [[0] * 3 for _ in range(n)]
        direct_y = [[0] * 3 for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                sign = 1 if i > j else -1
                for p in range(3):
                    direct_x[i][p] += terminal_payoff(p, second[j], sign, one, bet, raise_amount)
                for q in range(3):
                    direct_y[j][q] += terminal_payoff(first[i], q, sign, one, bet, raise_amount)
        if direct_x != first_values or direct_y != second_values:
            raise ArithmeticError("The independent direct-deal audit disagrees with payoff aggregation.")
    improvements_first = [max(v) - v[first[i]] for i, v in enumerate(first_values)]
    improvements_second = [v[second[j]] - min(v) for j, v in enumerate(second_values)]
    actual_total = sum(v[first[i]] for i, v in enumerate(first_values))
    if actual_total != sum(v[second[j]] for j, v in enumerate(second_values)):
        raise ArithmeticError("The two exact evaluations of the profile payoff disagree.")
    valid = max(improvements_first + improvements_second) == 0
    return {
        "valid": valid, "arithmetic": "unbounded_python_integers",
        "all_per_hand_plans_checked": 6 * n,
        "direct_ordered_deal_crosscheck": direct,
        "maximum_first_player_gain_scaled": max(improvements_first),
        "maximum_second_player_gain_scaled": max(improvements_second),
        "payoff_total_scaled": actual_total,
        "payoff_total": str(Fraction(actual_total, one)),
        "payoff_per_deal": str(Fraction(actual_total, one * n * (n - 1))),
    }


def extract_and_audit(data: ModelData, values: np.ndarray, direct: bool) -> dict:
    selected = values[:data.binary_count]
    rounded = np.rint(selected)
    if np.max(np.abs(selected - rounded)) > 1e-6 or not np.isin(rounded, (0, 1)).all():
        return {"evidence": "incumbent_failed_integer_extraction", "exact_equilibrium_verified": False}
    blocks = rounded.astype(int).reshape(2, data.n, 3)
    if not (blocks.sum(axis=2) == 1).all():
        return {"evidence": "incumbent_failed_one_hot_check", "exact_equilibrium_verified": False}
    first, second = blocks[0].argmax(axis=1).tolist(), blocks[1].argmax(axis=1).tolist()
    audit = audit_profile(first, second, data.scale, data.bet, data.raise_amount, direct)
    return {
        "evidence": "exact_pure_equilibrium" if audit["valid"] else "incumbent_failed_exact_audit",
        "exact_equilibrium_verified": audit["valid"], "exact_audit": audit,
        "first_player_plans": first, "second_player_plans": second,
    }


def write_checkpoint(path: Path, report: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backend", choices=("highs", "gurobi"), default="highs")
    parser.add_argument("--bet", type=Fraction, default=Fraction(2), help="Opening bet as a rational, e.g. 2 or 3/2")
    parser.add_argument("--raise", dest="raise_amount", type=Fraction, default=Fraction(6), help="Additional raise amount, not the final stake")
    parser.add_argument("--n-min", type=int, default=2)
    parser.add_argument("--n-max", type=int, default=140)
    parser.add_argument("--time-limit", type=float, default=30, help="Seconds per deck size")
    parser.add_argument("--threads", type=int, default=1)
    parser.add_argument("--output", type=Path, required=True, help="JSON checkpoint, rewritten after each completed instance")
    parser.add_argument("--export-lp", type=Path, help="Also export each instance as a portable CPLEX LP file")
    parser.add_argument("--direct-audit", action="store_true", help="Also enumerate all ordered deals to check each positive profile; costs O(n^2)")
    args = parser.parse_args()
    if args.bet <= 0 or args.raise_amount <= 0 or args.n_min < 2 or args.n_max < args.n_min or args.time_limit <= 0 or args.threads < 1:
        parser.error("Require positive bets/time/threads and 2 <= n-min <= n-max.")
    report = {
        "schema_version": 1, "created_utc": datetime.now(timezone.utc).isoformat(),
        "game": "distinct cards without replacement; ante 1; one opening bet and one raise",
        "bet": str(args.bet), "raise_amount": str(args.raise_amount),
        "coefficient_scale": scaled_stakes(args.bet, args.raise_amount)[0],
        "first_player_plan_codes": dict(enumerate(P1_NAMES)),
        "second_player_plan_codes": dict(enumerate(P2_NAMES)),
        "run_config": {"backend": args.backend, "n_min": args.n_min, "n_max": args.n_max, "time_limit_per_instance": args.time_limit, "threads": args.threads},
        "evidence_note": EVIDENCE_NOTE, "results": [],
    }
    for n in range(args.n_min, args.n_max + 1):
        data = build_model(n, args.bet, args.raise_amount)
        if args.export_lp:
            export_lp(data, args.export_lp / f"raise_n{n:06d}.lp")
        solve = solve_highs if args.backend == "highs" else solve_gurobi
        try:
            result, values = solve(data, args.time_limit, args.threads)
        except Exception as exc:
            result, values = {"backend": args.backend, "evidence": "backend_error", "error": f"{type(exc).__name__}: {exc}"}, None
        result.update(n=n, variables=len(data.names), binary_variables=data.binary_count, constraints=len(data.row_names), matrix_nonzeros=data.matrix.nnz)
        if values is not None:
            result.update(extract_and_audit(data, values, args.direct_audit))
        else:
            result.setdefault("evidence", "solver_reported_infeasible" if result.get("solver_reported_infeasible") else "unresolved")
            result["exact_equilibrium_verified"] = False
        report["results"].append(result)
        write_checkpoint(args.output, report)
        print(json.dumps({k: result[k] for k in ("n", "evidence", "solver_seconds") if k in result}), flush=True)
        if result["evidence"] == "backend_error":
            raise SystemExit(result["error"])


if __name__ == "__main__":
    main()
