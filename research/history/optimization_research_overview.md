# Poker optimization research starter

> **Historical research roadmap.** Player 2's separate Newman pure-optimality question was subsequently resolved; Player 1's remains open. See the [Newman results](../newman/README.md) and [current open questions](../../docs/open-problems.md). Commands below use the original package layout; use the [reproduction guide](../../docs/reproduction.md) for the repository layout.

Prepared December 5, 2026, following examination of Kulhia and Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker* (December 4, 2026).

Source paper: https://zenodo.org/records/24840890

Source-code snapshot examined: https://github.com/jaakkokulhia/game-theory-pack/tree/0d1d468

## What this package contains

| File | Purpose and status |
|---|---|
| [newman_extension_notes.md](../newman/newman_extension_notes.md) | Complete mathematical proofs derived from the paper's Theorem 45: the lattice representation, general correction sign/zeros/reflection, a four-candidate value formula, exact bet saturation, and sharp convergence order. Research draft; priority not checked; not Lean-formalized. |
| [newman_extension_check.py](../newman/newman_extension_check.py) | Exact rational checks against the paper's original scalar objective. Python standard library only. Its functions also compute exact values and saturation cutoffs. |
| [newman_verification.json](../newman/newman_verification.json) | Recorded output of the exact checker. |
| [raise_pure_search.py](../raises/raise_pure_search.py) | Unrestricted pure-equilibrium MILP with linear-size sparse prefix formulation, optional Gurobi backend, portable LP export, and independent exact positive-witness verification. |
| [raise_search_notes.md](../raises/raise_search_notes.md) | Formulation proof, two partial canonicalization lemmas, usage, and the remaining mathematical question. |
| [raise_pilot_summary.json](../raises/raise_pilot_summary.json) | Preserved aggregate results of the earlier dense prototype on all 139 deck sizes from 2 through 140, with opening bet 2 and additional raise 6. Not a raw solver log. |
| `examples/raise_smoke_31.json` | Exact positive witness for 31 distinct cards, opening bet 2, additional raise 6; value 3/31. |
| `examples/raise_smoke_rational.json` | Exact positive witness for 2 cards, opening bet 1/2, additional raise 3/2; value zero. |
| `examples/*.lp` | Portable exported models for those two examples. Commercial imports have not been exercised here. |
| [dependent_hands_research_notes.md](../dependent-hands/dependent_hands_research_notes.md) | A two-parameter polynomial copula, sparse LP, exploratory results, routes to continuum certificates, and a counterexample to classification by correlation sign. |
| [dependent_hands_sparse_lp.py](../dependent-hands/dependent_hands_sparse_lp.py) | Previously tested exploratory dependent-hand LP at fixed bet 2. Floating-point output; no continuum certificate. |
| [requirements.txt](../../requirements.txt) | NumPy and SciPy dependencies for the optimization scripts. Gurobi is optional and must be installed/licensed separately. |

## New exact deductions

Write V(n,b) for the finite Newman game's value, with n distinct cards dealt without replacement, ante one, allowed opening bets 1,...,b, and no raises. Set

```math
T_s=(s+1)(s+2)/2,\qquad
u_b=\left(1+\sum_{s=1}^bT_s^{-2}\right)^{-1},\qquad
a_b=1-u_b.
```

The key representation is

```math
n(n-1)V(n,b)=\min_x\left[\phi(n-1/2-x)+\sum_{s=1}^b\phi(x/T_s)\right],
\qquad
\phi(z)=z^2-\operatorname{dist}(z,\mathbb{Z})^2.
```

All minimizers lie within distance one of u_b(n-1/2); a minimizing breakpoint lies on the half-integer grid. Consequently four explicitly chosen half-integers suffice, independent of deck size or correction period. This is O(b) rational arithmetic operations, not a linear bit-complexity bound.

For every b>=2, the correction

```math
\kappa_b(n)=n(n-1)[V(n,b)-a_b]
```

is nonpositive, vanishes exactly for n congruent to 0 or 1 modulo the paper's period L_b, and is symmetric under n -> 1-n modulo L_b. The notes give a general half-integer lattice inequality proving these statements.

The exact saturation cutoff is

```math
h_b=(b+2)(b+3)/4,\qquad
S_b=1+\lfloor h_b\rfloor+
\left\lfloor\sum_{s=1}^b\frac{\lfloor h_b/T_s+1/2\rfloor}{T_s}\right\rfloor.
```

Then V(n,b)=V(n,infinity) exactly when n<=S_b. The least necessary cap satisfies

```math
b_{\rm sat}(n)\sim\sqrt{\frac3{\pi^2-9}}\sqrt n
=1.8573757147\ldots\sqrt n.
```

The unlimited-cap value approaches the paper's continuous-integer-bet limit strictly from below, with

```math
0<V_\infty-V(n,\infty)=\Theta(n^{-3/2}),\qquad
V_\infty=\frac{4\pi^2-39}{4\pi^2-36}.
```

These deductions are accompanied by proofs. Finite tests are supporting checks rather than their justification. None is claimed to have been accepted by a proof assistant or established as novel in all prior literature.

## Run the exact Newman checks

From the unpacked directory:

```bash
python3 newman_extension_check.py
```

The recorded run checks 880 objective identities, 390 exact values against direct minimization of the original Theorem 45 objective, 275 arithmetic cases, and 48 saturation-boundary cases.

The functions can also be imported:

```python
from fractions import Fraction
from newman_extension_check import four_value, saturation_cutoff

n, b = 100, 17
value = four_value(n, b) / (n * (n - 1))
print(value)                 # exact Fraction, value per deal
print(float(value))
print(saturation_cutoff(b))  # 111: cap 17 is sufficient exactly through n=111
```

## Run the unrestricted raised-bet search

Use Python 3.10 or newer with NumPy and a SciPy version providing `scipy.optimize.milp`.

```bash
python3 -m pip install -r requirements.txt
python3 raise_pure_search.py \
  --backend highs --bet 2 --raise 6 \
  --n-min 31 --n-max 31 --direct-audit \
  --output check_31.json
```

For an initial Gurobi sweep on the workstation:

```bash
python3 raise_pure_search.py \
  --backend gurobi --bet 2 --raise 6 \
  --n-min 2 --n-max 500 \
  --time-limit 60 --threads 4 \
  --output raise_B2_R6_to500.json
```

The time limit is **per deck size**. Cases can become difficult; the command is an experimental setup, not a promised runtime or completion guarantee. The program checkpoints JSON after each completed instance. `--raise` is the additional raise amount: the final called stake is ante + opening bet + raise.

To export portable models for CPLEX, Gurobi, or COPT:

```bash
python3 raise_pure_search.py \
  --backend highs --bet 3/2 --raise 2 \
  --n-min 2 --n-max 40 --time-limit 5 \
  --export-lp lp_B3over2_R2 \
  --output export_run.json
```

This both exports and solves; there is no export-only mode. Use a separate export directory for each stake pair. A solve performed externally does not automatically run the Python exact witness audit.

### Evidence levels

- `exact_pure_equilibrium`: selected plans passed every per-hand deviation check with unbounded integer arithmetic. This is a mathematical existence certificate for that finite game.
- `solver_reported_infeasible`: floating-point MILP evidence. It is not an independently checked infeasibility proof.
- `unresolved`: time limit or other nonconclusive status.
- `incumbent_failed_exact_audit`: a returned profile did not pass the exact game-rule check; it is not accepted.

The supplied HiGHS path was exercised. The Gurobi adapter and commercial LP imports require testing in the workstation environment. The original 139-instance pilot and all smoke checks ran in the original research environment. Individual pilot profiles and timings were not retained; the pilot file is explicitly an aggregate summary. The two newer example witnesses are retained in full.

## Historical optimization research sequence

1. **Unrestricted raised-bet existence.** Compare the complete MILP's positive/negative pattern against the paper's six-threshold criteria. Begin with opening bet 2 and additional raise 6, then independent rational stake pairs. The goal is to prove that whenever a pure equilibrium exists, a canonical threshold equilibrium exists, or find an exact counterexample to that existence classification. Nonthreshold profiles alone do not disprove it.
2. **Mixed raised-bet values.** Relax the binary variables in the same formulation to [0,1]. The resulting sparse LP characterizes mixed equilibria. Reconstruct rational primal-dual solutions and verify them exactly before conjecturing residue formulas. This relaxed solver/certificate path is a next implementation step, not a feature of the supplied pure-profile CLI.
3. **Pure optimality of each Newman player separately (historical target).** Player 2's classification was subsequently completed in the [pure Player 2 note](../newman/newman_pure_player2_notes.md). Player 1's classification remains open. The four-candidate value provides an exact benchmark for further integer feasibility searches and arithmetic descriptions.
4. **Dependent-hand phases.** Hold theta fixed in the polynomial copula while varying eta. Record candidate interval shapes, then use exact polynomial or interval calculations to bound continuum best responses. Grid mixing alone is not a theorem of necessary randomization.
5. **Richer finite games.** Add multiple bet sizes with a response raise, repeated ranks, and longer finite betting trees after the certificate infrastructure is in place.

For an example 16-core workstation, start by benchmarking four independent jobs with four solver threads each against eight jobs with two threads each and a single larger job. Choose measured throughput rather than assuming all logical threads help. Keep deterministic seeds/settings and save each model, solver version, statuses, candidate strategies, and verification results. Licensing may affect the usable number of concurrent commercial solver processes.

CPU MILP search and exact rational/integer verification are the immediate workloads. Benchmark a supported GPU on sufficiently large continuous LPs or supported root-relaxation/heuristic tasks. Gurobi 14 documents GPU PDHG and a GPU-capable PDHG MIP heuristic; COPT 8 documents GPU LP and root-relaxation support. Sparse linear-size models may be too small for GPU overhead to pay off.

Official references checked December 5, 2026:

- https://docs.gurobi.com/projects/optimizer/en/current/reference/releasenotes/changes.html
- https://guide.coap.online/copt/en-doc/parameter.html
- https://www.ibm.com/docs/en/icos/22.1.2?topic=optimizer-introducing-parallel-mip-optimization

## Dependent-hand prototype

```bash
python3 dependent_hands_sparse_lp.py
```

This reproduces the exploratory grid sequence for bet 2, theta=0, eta=0.8. The density has uniform marginals and zero Pearson correlation. The reported LP values and mixing fractions are not certified continuum conclusions. See the accompanying notes for the sparse prefix-moment derivation and exact verification route.
