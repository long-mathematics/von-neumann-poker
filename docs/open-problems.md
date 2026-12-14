# Remaining research questions

The [results catalogue](results.md) records what is proved. The items here remain open in this repository. The [conjecture register](../README.md#conjecture-status-and-sources) also tracks earlier solutions, partial answers, and open questions from the source literature.

Two companion papers supply further problems on discrete games. In the [war of attrition](finite-war-of-attrition.md), the conceding-bidder question W5 is open for general grids. In [discrete auctions](discrete-auctions.md), A5 asks whether a three-bidder pure first-price equilibrium in undominated strategies can be asymmetric. A9 asks whether subtracting the logarithmic correction leaves a convergent expected-payment remainder in a two-bidder all-pay auction.

## Finite games and equilibrium forms

- **Raises and combined menus.** At bet 2 and additional raise 6 the finite certificates settle decks 2 through 140. Determine whether every deck permitting a pure equilibrium also permits one in the continuous threshold order, including other stakes and more betting rounds. Classify values for general menus combining opening bets and raises. [Raised games](../research/raises/README.md) · [13-card value](../research/raises/mixed-value-13.md) · [Finite extensions](../research/finite-extensions/README.md)
- **Suited decks and opening bets.** The large-deck suited existence criterion covers small bets, and finite rational opening sets admit an effective periodic existence test. Exact finite-game algorithms give the suited players’ separate losses. Seek simpler loss formulas and classify the remaining strategy profiles and arbitrary real menus. [Finite extensions](../research/finite-extensions/README.md)
- **Three-player games.** The equal-caller threshold family has a density at every positive bet. An effective discrepancy bound holds when the three thresholds and 1 are rationally independent and the bet is algebraic. Seek sharper rates, rates on dependent phase orbits, and the contribution of unrestricted equilibrium forms. In three-player Kuhn, classify the branches beyond the all-check range and the four-card results. [All-bet density and the all-check branch](../research/three-player/all-bet-density.md)
- **Kuhn menus and loss formulas.** For $n\ge4$, determine the new value and equilibrium when additional opening sizes improve play. Extend the three-card solution for independent finite menus to larger decks. For the rational-bet pure losses, seek simpler numerator and denominator formulas for the coefficients and onsets. [All-deck and menu results](../papers/kuhn-all-bets/README.md) · [Pure-loss onsets](../research/kuhn/sharp-onsets.md)

## Loss distributions and asymptotics

- **Kuhn distributions.** The ordinary prefixes fail to converge at unbounded type and for an explicit family of quadratic bets. A bounded-type example also lacks a logarithmic law. Logarithmic tightness has an exact criterion at every irrational bet. Determine the finite parts of the Kuhn logarithmic cluster laws and the ordinary laws at bounded type. [Cusp theorem](../research/diophantine-extensions/cusp_loss.md)
- **Von Neumann distributions.** The full compactified logarithmic cluster law now includes both zero and escaping mass. At one prescribed bet, reflected periodic orbit measures give the same mixture and the log loss converges while lattice occupations do not. Characterize further degeneracies and obtain quantitative convergence rates and higher moments. At bet equal to the square root of two a certified first-moment enclosure and an all-overlap fixed-phase CDF algorithm are available. [Cusp classification](../research/diophantine-extensions/cusp_loss.md) · [Quadratic moment and CDF](../research/quadratic-bets/sqrt2-moment-and-cdf.md)
- **Higher-degree algebraic bets.** An all-deck order-$n^{2/3}$ bound is equivalent to bounded partial quotients of $b/(b+2)$. The available effective estimates do not establish bounded partial quotients of higher-degree algebraic irrationals. [Effective bounds](../research/diophantine-extensions/balanced_algebraic_bounds.md)
- **Unlimited integer-bet Newman.** The remainder after the leading term is $O(n^{-7/4})$. Its sharp order, any second coefficient, and the possibility of an oscillating correction remain open. [Remainder proof](../research/newman/newman_remainder.md)

## Dependent hands

A positive continuous reverse-TP2 density suffices for a pure equilibrium. In a zero-correlation polynomial example the unique equilibrium forces both players to mix on the same interval. Determine the phase diagram throughout the polynomial family. Classify other joint hand laws, including general complete mixes. The random-share simplex game and the all-bet negative-FGM transition are resolved in the linked research drafts. [Pure equilibria](../research/dependent-hands/reverse-likelihood.md) · [Polynomial benchmark](../research/dependent-hands/polynomial-equilibrium.md) · [Share solution](../research/dependent-hands/random-share-equilibrium.md) · [FGM curve](../research/dependent-hands/fgm-critical-curve.md)

## Verification

The new proofs are research drafts. Independent review, proof-assistant formalization of the analytic steps, and further direct checks of the exact certificates remain worthwhile. See the [audit record](audit-record.md) and [reproduction commands](reproduction.md).
