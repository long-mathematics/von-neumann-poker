# Finite poker with one raise

The [research notes](raise_search_notes.md) give a sparse unrestricted pure-equilibrium feasibility formulation and two partial canonicalization lemmas. The code searches for an equilibrium witness; it does not enumerate every equilibrium.

The CLI's `--bet` is the additional opening bet and `--raise` is the additional raise amount. A called raise gives net stake `1 + bet + raise`.

## Reproduce a positive witness

From the repository root, after installing [requirements.txt](../../requirements.txt):

```bash
python3 research/raises/raise_pure_search.py \
  --backend highs --bet 2 --raise 6 \
  --n-min 31 --n-max 31 --direct-audit \
  --output build/raises/check_31.json
```

The retained [31-card witness](examples/raise_smoke_31.json) has exact value $3/31$. The [rational-stake two-card witness](examples/raise_smoke_rational.json) has value zero. `make check` verifies both retained profiles directly with rational ordered-deal payoffs, without running a solver or importing NumPy/SciPy.

## Evidence levels

| Record | Meaning |
|---|---|
| `exact_pure_equilibrium` | Every per-hand deviation was checked with exact arithmetic; a finite existence certificate |
| `solver_reported_infeasible` | Floating-point MILP result; no independent exact negative certificate |
| `unresolved` | Time limit or another nonconclusive result |
| Failed extraction/audit | Returned profile was not accepted as a certificate |

The [139-instance pilot](raise_pilot_summary.json) is an aggregate record from an earlier dense prototype. Individual pilot profiles and timing logs were not retained. The two later witnesses are retained in full with their [portable LP models](examples/).

Gurobi is an optional licensed backend; its adapter and commercial imports were not exercised in the recorded environment. `--export-lp` both exports and solves, and is not an export-only mode. The time limit is per deck size.

The conjecture that existence of any pure equilibrium implies existence of a canonical threshold equilibrium remains open. An equilibrium with nonthreshold indifferent actions is not a counterexample to that existence conjecture.

The [exact 2–140 deck classification](finite-exclusions.md) certifies all 77 unrestricted exclusions and gives each player’s separate pure-optimality flag. The [verifier](check_bet2_raise6.py) takes rational mixed strategies as input and runs an exhaustive integer prefix search.
