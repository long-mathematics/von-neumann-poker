# Remaining research questions

The [results catalogue](results.md) records what is proved. The items here remain open in this repository. The [conjecture register](../README.md#conjecture-status-and-sources) also tracks earlier solutions, partial answers, and open questions from the source literature.

## 1. Separate pure optimality of Player 1 in finite Newman poker

Player 2's classification is complete for integer caps $b\ge2$. The corresponding classification for Player 1 is not. The exact four-candidate value is a benchmark for integer feasibility formulations and arithmetic conjectures. Keep separate pure optimality distinct from existence of a pure equilibrium for both players.

For the cap-two game, the source's §23.4 reports, only over $41\le n\le90$, the residue pattern

```math
n\bmod41\in\{0,1,2,16,17,18,24,25,26,40\}.
```

A concrete target is to prove or refute its eventual exactness and determine all small exceptions. The missing ingredient is a finite-state or block-extension reduction giving necessity as well as sufficiency; agreement over several periods is not an infinite proof.

## 2. Negative FGM dependence

The [negative-dependence note](../research/dependent-hands/negative_fgm_transition.md) proves existence of a lowest-hand transition for every positive bet and confines every transition to $\sqrt2-1< q<1$, where $q=-\theta$. Exact resultant/Sturm certificates prove uniqueness for bets 1 and 2.

The remaining question is uniqueness for every positive bet. The three physical polynomial equations and the explicit eliminant provide an exact starting point. A monotonicity argument or a certified positivity decomposition could settle the general case. Strict decrease of a globally defined critical curve $q_c(b)$, and its conjectural limit $\sqrt2-1$ as $b\to\infty$, are further questions, not proved conclusions.

## 3. Pure equilibria with raises beyond the assumed threshold order

The unrestricted sparse MILP can search the complete finite game. The principal question is whether existence of any pure equilibrium implies existence of one of the canonical threshold form used in the source. A nonthreshold equilibrium alone does not refute this existence statement.

Positive witnesses can be certified exactly by the included checks. A negative claim requires an exact infeasibility certificate or a mathematical obstruction; a floating-point solver status is insufficient.

## 4. Certified continuum equilibria for richer dependent-hand densities

The two-parameter polynomial copula separates dependence not visible in Pearson correlation. The current grid LP provides exploratory evidence. Next steps are exact polynomial or interval verification of continuum best responses, followed by a phase classification. Grid mixing does not itself prove that every continuum equilibrium must randomize.

## 5. Noncompact logarithmic laws and explicit distributions

The ordinary rational–irrational classification, exact power exponent, sharp logarithmic-bound criterion, and metric dimension spectrum are complete. For bounded-type bets, the [logarithmic-law notes](../research/diophantine-extensions/bounded_type_logarithmic_laws.md) give the complete occupation-mixture cluster criterion and an explicit example with no logarithmic limit. Thus the blanket assertion that every bounded-type bet has a logarithmic law is false.

The [probability-limit transfer](../research/diophantine-extensions/haar_logarithmic_law.md) gives the Haar mixture for almost every bet. What happens along subsequences on which some or all of the lattice occupation mass escapes to the cusp? Can one characterize tightness of the logarithmic loss distributions in terms of the diagonal orbit?

Other questions include explicit piecewise formulas and rigorously enclosed moments for selected quadratic bets, optimal common-tail endpoints in broader bounded-type classes, quantitative convergence to subsequential laws, and injectivity or degeneracies of the occupation-measure mixture map. Unbounded moments need separate tail estimates and uniform integrability.

The [effective algebraic-bet theorem](../research/diophantine-extensions/effective_algebraic_bets.md), conditional on the announced effective Roth statement, adds computable $O(n^{2/3+\varepsilon})$ constants and value-error cutoffs. It does not settle the $O(n^{2/3})$ endpoint for higher-degree algebraic bets, which remains equivalent to bounded partial quotients, or a logarithmic growth bound or distribution for those bets.

## 6. Three-player equilibrium densities beyond the generic threshold theorem

The [density theorem](../research/three-player/three_player_density.md) settles the source's equal-caller-threshold family for bets 1–4 and for every positive bet outside a countable exceptional set. It leaves:

- A classification of the exceptional bet parameters and the density at those parameters.
- Effective error terms for the counting function.
- The contribution of other threshold arrangements or unrestricted pure equilibrium forms.

The proved density counts the specified family; it is not a classification of all deck sizes admitting some pure equilibrium.

## 7. Further terms in the unlimited integer-bet Newman asymptotic

The [leading-constant theorem](../research/newman/newman_leading_constant.md) replaces the order estimate by an exact asymptotic equivalent involving $\zeta(3/2)$. A useful next problem is an effective remainder and the structure of any oscillatory second correction. The infinite rounding-energy representation isolates the arithmetic quantity that must be controlled.

## 8. Verification and richer finite games

Proof-assistant formalization, rational primal-dual certificates for mixed raised-bet values, repeated ranks, multiple response bet sizes, and longer finite betting trees are potential extensions. The existing tools do not implement all of these models.

## 9. Loss distributions in two-player Kuhn poker

The upper growth exponent is now known for every irrational bet, as is the exact criterion for each uniform power bound. Which ordinary and logarithmic empirical laws arise for the normalized Kuhn loss? The two-sided comparison allows multiplicative constants and does not determine a limiting law. [Kuhn growth proof](../research/kuhn/exact-growth.md)

For rational bets, can the least onsets and the residue constants, slopes and intercepts be expressed directly in terms of the numerator and denominator? Finite algorithms determine the least onsets for both players, and every bet-two formula starts at its first legal deck. The window enumeration for Player 1 can be large. [Sharp-onset results](../research/kuhn/sharp-onsets.md)

## Computational priorities

Use the exact value formulas to reduce the search space before a large optimizer run. Preserve model files, solver versions, parameter settings, statuses, strategy witnesses, and independent verification output. The Gurobi adapter and commercial LP imports have not been exercised in the recorded environment; they require a local licensed installation. No workstation-scale calculation is assumed by the completed theorems.
