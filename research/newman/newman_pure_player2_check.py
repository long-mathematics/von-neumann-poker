#!/usr/bin/env python3
"""Exact checks of the all-cap pure-optimal-Player-2 classification.

Standard library only. No floating point and no optimization package required.
This supports the accompanying proof; it is not a formal proof assistant.
Run: python3 newman_pure_player2_check.py
"""

from fractions import Fraction as F
from functools import lru_cache
from math import ceil, floor, lcm
import json
import time


def triangles(b):
    return tuple((s + 1) * (s + 2) // 2 for s in range(1, b + 1))


@lru_cache(None)
def parameters(b):
    ts = triangles(b)
    u = 1 / (F(1) + sum((F(1, t * t) for t in ts), F(0)))
    H = lcm(*ts)
    rate = H / u
    return u, H, rate.numerator, rate.denominator


def theorem(n, b):
    if n == 2 or (b, n) in {(2, 5), (3, 9), (4, 14)}:
        return True
    _, _, P, Q = parameters(b)
    return (Q * n) % P <= Q


def canonical_counts(n, b):
    _, H, P, Q = parameters(b)
    q, rem = divmod(Q * n, P)
    if q < 1 or rem > Q:
        return None
    return tuple(2 * H * q // (s + 2) for s in range(1, b + 1))


def rounded_counts(m, b):
    return tuple((m + s + 1) // (s + 2) for s in range(1, b + 1))


def pure_objective(C, n):
    """Original integer-count U(C), not a canonical/residue shortcut."""
    m = min((s + 2) * c for s, c in enumerate(C, 1))
    total = 0
    for k in range(n):
        best = max(0, 2 * k - m)
        for s, c in enumerate(C, 1):
            best = max(best, s * (c - 1 - 2 * k))
        total += best
    return total


def original_objective_scaled(m, n, b, denominator):
    """Exactly denominator times Theorem 45's original scalar objective."""
    coefficients = tuple(s * denominator // (s + 2)
                         for s in range(1, b + 1))
    total = 0
    for k in range(n):
        best = max(0, (2 * k - m) * denominator)
        for s, coefficient in enumerate(coefficients, 1):
            best = max(best, coefficient * m - s * (2 * k + 1) * denominator)
        total += best
    return total


def original_value(n, b):
    """Exhaustive exact scalar minimization, independent of four-candidate formula.

    Every envelope breakpoint is an integer: bluff/zero crossings are 2k;
    consecutive value-line crossings are T_s*(2k+1). Positive bluff and value
    terms cannot coexist. A minimum is attained in [0,2n-2]. Thus scanning all
    integer levels in that interval includes a continuous global minimum.
    """
    denominator = lcm(*range(3, b + 3))
    return F(min(original_objective_scaled(m, n, b, denominator)
                 for m in range(2 * n - 1)), denominator)


def pure_exists_by_threshold_scan(n, b, value):
    """Scan every rounded threshold level 0..3n, using exact U(C).

    Sorting and rounding preserve at least one pure optimum if any exists;
    this is the integer-threshold reduction, without the new classification.
    """
    if value.denominator != 1:
        return False
    seen = set()
    for m in range(3 * n + 1):
        C = rounded_counts(m, b)
        if max(C) > n or C in seen:
            continue
        seen.add(C)
        result = pure_objective(C, n)
        assert result >= value
        if result == value:
            return True
    return False


def scalar_envelope(m, b, k):
    return max([F(0), F(2 * k - m)] +
               [F(s * m, s + 2) - s * (2 * k + 1)
                for s in range(1, b + 1)])


def derivative_constants(m, b):
    x = F(m, 2)
    ts = triangles(b)
    left = ceil(x) + sum((F(ceil(x / t - F(1, 2)), t) for t in ts), F(0))
    right = 1 + floor(x) + sum((F(floor(x / t + F(1, 2)), t) for t in ts), F(0))
    return left, right


def main():
    start = time.perf_counter()
    counts = {"finite_reduction_levels": 0,
              "rounding_witness_caps": 0,
              "original_objective_and_pure_scans": 0,
              "canonical_strategy_checks": 0}

    # Independent arithmetic verification of the complete small-s reduction.
    expected = {1: [7, 8], 2: [3, 12, 15], 3: [24, 48], 4: [], 5: [60]}
    for s in range(1, 6):
        M = lcm(*range(3, s + 2)) if s >= 2 else 1
        bound = (s + 1) * (s + 2) * (s + 3) // 2
        T = (s + 1) * (s + 2) // 2
        Tnext = (s + 2) * (s + 3) // 2
        possible = []
        for m in range(3, bound):
            if m % M:
                continue
            contains_odd = any(F(m, Tnext) <= j <= F(m, T)
                               for j in range(1, floor(F(m, T)) + 2, 2))
            if not contains_odd:
                possible.append(m)
            counts["finite_reduction_levels"] += 1
        assert possible == expected[s], (s, possible)
    for s in range(6, 12):
        assert lcm(*range(3, s + 2)) > (s + 1) * (s + 2) * (s + 3) // 2

    expected_n = {3: 2, 7: None, 8: 5, 12: 7, 15: 9, 24: 14, 48: 28, 60: 35}
    derivative_table = []
    for m, n in expected_n.items():
        lower = derivative_constants(m, 2)[0]
        upper = derivative_constants(m, max(2, m))[1]
        candidates = [k for k in range(2, 100) if lower <= k <= upper]
        assert candidates == ([] if n is None else [n])
        derivative_table.append({"m": m, "lower": str(lower), "upper": str(upper), "n": n})

    # Exact cardwise witnesses. For each fixed m, caps above m cannot change
    # the envelope or the rounded value terms, so the bounded cap scan suffices.
    witnesses = [
        (7, 2, None, 2, 0, 2, F(3, 2)),
        (8, 3, None, 3, 0, 3, F(2)),
        (12, 3, None, 3, 0, 6, F(21, 5)),
        (15, 2, 2, 2, 0, 6, F(11, 2)),
        (15, 4, None, 4, 0, 8, F(6)),
        (24, 3, 3, 3, 0, 12, F(57, 5)),
        (24, 5, None, 5, 0, 15, F(85, 7)),
        (48, 3, None, 3, 1, 21, F(20)),
        (60, 5, None, 5, 1, 30, F(28)),
    ]
    for m, firstcap, lastcap, s, k, gain, bound in witnesses:
        for b in range(firstcap, (lastcap if lastcap is not None else m + 1) + 1):
            C = rounded_counts(m, b)
            assert s * (C[s - 1] - 1 - 2 * k) == gain
            assert scalar_envelope(m, b, k) <= bound < gain
            counts["rounding_witness_caps"] += 1

    # Independent direct-value and all-integer-threshold comparison.
    # b=2 covers the complete first two periods, including the source's range.
    grids = [(n, 2) for n in range(2, 91)]
    grids += [(n, b) for b in range(3, 11) for n in range(2, 41)]
    for n, b in grids:
        value = original_value(n, b)
        actual = pure_exists_by_threshold_scan(n, b, value)
        assert actual == theorem(n, b), (n, b, value, actual)
        counts["original_objective_and_pure_scans"] += 1

    # Canonical strategies for caps beyond the exhaustive grid, and complete
    # residue arithmetic for b<=4. Derivative equalities check exact optimality.
    period_table = []
    for b in range(2, 13):
        u, H, P, Q = parameters(b)
        assert 2 * H == lcm(*range(3, b + 3))
        period_table.append({"b": b, "H": H, "u": str(u), "P": P, "Q": Q})
        for q in (1, 2, 7, Q):
            x = H * q
            n = ceil(F(P * q, Q))
            C = canonical_counts(n, b)
            assert C == tuple(2 * x // (s + 2) for s in range(1, b + 1))
            assert 0 <= Q * n - P * q <= Q
            assert F(x) / u - n <= 0 <= F(x) / u - n + 1
            assert all(0 <= c <= n for c in C)
            counts["canonical_strategy_checks"] += 1
        if b <= 4:
            residues = {pow(Q, -1, P) * j % P for j in range(Q + 1)}
            assert len(residues) == Q + 1
            for n in range(P, 2 * P):
                assert ((Q * n) % P <= Q) == (n % P in residues)
    assert {pow(6, -1, 41) * j % 41 for j in range(7)} == {0, 1, 7, 14, 21, 28, 35}

    # Exact exceptional totals and counts.
    exceptional_checks = []
    for b, n, m, expected_total in [(2, 5, 8, 2), (3, 9, 15, 9), (4, 14, 24, 24)]:
        C = rounded_counts(m, b)
        left, right = derivative_constants(m, b)
        assert left <= n <= right
        assert pure_objective(C, n) == original_value(n, b) == expected_total
        exceptional_checks.append({"b": b, "n": n, "m": m, "counts": C, "total": expected_total})

    print(json.dumps({
        "status": "All exact checks passed",
        "counts": counts,
        "derivative_table": derivative_table,
        "period_table": period_table,
        "exceptional_checks": exceptional_checks,
        "seconds": round(time.perf_counter() - start, 3),
        "scope": "Exact implementation checks of the accompanying proof; not Lean or a priority audit"
    }, indent=2))


if __name__ == "__main__":
    main()
