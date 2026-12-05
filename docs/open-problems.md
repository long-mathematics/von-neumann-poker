# Remaining research questions

The [results catalogue](results.md) records what is proved. The items here remain open in this repository.

## 1. Separate pure optimality of Player 1 in finite Newman poker

Player 2's classification is complete for integer caps $b\ge2$. The corresponding classification for Player 1 is not. The exact four-candidate value is a benchmark for integer feasibility formulations and arithmetic conjectures. Keep separate pure optimality distinct from existence of a pure equilibrium for both players.

## 2. Negative FGM dependence

The positive-dependence sign question is resolved. The proposed unique transition for negative dependence is not. A useful target is a monotonicity argument for the relevant endpoint or free-boundary equations, with certified parameter ranges.

## 3. Pure equilibria with raises beyond the assumed threshold order

The unrestricted sparse MILP can search the complete finite game. The principal question is whether existence of any pure equilibrium implies existence of one of the canonical threshold form used in the source. A nonthreshold equilibrium alone does not refute this existence statement.

Positive witnesses can be certified exactly by the included checks. A negative claim requires an exact infeasibility certificate or a mathematical obstruction; a floating-point solver status is insufficient.

## 4. Certified continuum equilibria for richer dependent-hand densities

The two-parameter polynomial copula separates dependence not visible in Pearson correlation. The current grid LP provides exploratory evidence. Next steps are exact polynomial or interval verification of continuum best responses, followed by a phase classification. Grid mixing does not itself prove that every continuum equilibrium must randomize.

## 5. Explicit distribution formulas and logarithmic laws beyond the quadratic case

The ordinary rational–irrational classification and the exact growth exponent are complete. Quadratic bets also have a proved logarithmic distribution. The general theorem makes no logarithmic-limit assertion for arbitrary irrational bets.

Useful further questions include explicit piecewise formulas and rigorously enclosed moments for selected quadratic bets, optimal common-tail endpoints in broader bounded-type classes, quantitative convergence to subsequential laws, and conditions for logarithmic limits in nonperiodic settings.

## 6. Verification and richer finite games

Proof-assistant formalization, rational primal-dual certificates for mixed raised-bet values, repeated ranks, multiple response bet sizes, and longer finite betting trees are potential extensions. The existing tools do not implement all of these models.

## Computational priorities

Use the exact value formulas to reduce the search space before a large optimizer run. Preserve model files, solver versions, parameter settings, statuses, strategy witnesses, and independent verification output. The Gurobi adapter and commercial LP imports have not been exercised in the recorded environment; they require a local licensed installation. No workstation-scale calculation is assumed by the completed theorems.
