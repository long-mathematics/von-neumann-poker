# A 13-card raised game with a pure optimum for only one player

With 13 distinct ranks, unit antes, an opening bet of 2 and an additional raise of 6, the exact value is **$4/39$ per deal**. Player 1 can attain it purely. Every optimal Player 2 strategy mixes. This gives both a mixed value outside the source threshold-equilibrium list and an analytic exclusion of unrestricted pure equilibria at that deck. [Source, Theorem 62, Table 14 and §23.2](https://zenodo.org/records/24840890)

Player 1 opens and folds to a raise on ranks 1 and 12, opens and calls a raise on 13, and checks 2 through 11. The following optimal response probabilities are given in sixths.

| Player 2 ranks | Fold | Call | Raise |
|---|---:|---:|---:|
| 1, 2, 4, 5, 8, 9 | 6 | 0 | 0 |
| 3 | 5 | 0 | 1 |
| 6, 7, 11, 12 | 0 | 6 | 0 |
| 10 | 4 | 2 | 0 |
| 13 | 0 | 4 | 2 |

Summing the minimizing response at each Player 2 rank gives 16 chips over the 156 ordered deals. Summing the maximizing response to the displayed mixture gives the same 16. The [exact certificate](check_mixed_value.py) evaluates both bounds directly from the terminal payoffs.

Suppose there were a pure optimal Player 2 strategy. It must minimize against this particular optimal first player, and in turn make each of his chosen actions optimal. Directly evaluating fold, call and raise against his plan gives $(12,16,16)$ at rank 1, $(-8,-10,-4)$ at rank 12 and $(-8,-16,-16)$ at rank 13, in first-player chips. Hence rank 1 folds, 12 calls and 13 calls or raises. At rank 12, calling a raise rather than folding would gain 12 for each raise below and lose 6 for a raise above. Since folding to a raise is optimal, no rank below 12 can raise.

Write $J$ for the number of nonfolding ranks. At rank 1, opening and folding to a raise returns $12-4J$, at least the checking payoff $-12$, so $J\le6$. At rank 2, the same opening returns $12-4(J-\mathbf1_{\{2\text{ continues}\}})$, since rank 1 folds. This must be at most $-10$, hence $J=6$. At rank 11 the two higher cards both continue. At least three lower cards must then call, since at most one of the six continues can be rank 11 itself. Opening and folding to a raise therefore returns at least $12+2\cdot3-4\cdot2=10$, above the checking payoff 8. This contradicts optimality.
