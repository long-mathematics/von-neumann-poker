# Exact pure-equilibrium exclusions for the pot-sized one-raise game

For the distinct-card game with opening bet 2 and additional raise 6, the 139 deck sizes from 2 through 140 yield the following exhaustive counts. An optimal pure strategy refers to the unconstrained mixed value of the game.

| Separately optimal pure players | Number of decks |
|---|---:|
| Both | 62 |
| Player 1 alone | 38 |
| Player 2 alone | 7 |
| Neither | 32 |

The joint existence set is exactly $2,3$, $7$–$12$, $31$–$36$, $40$–$45$, $49$–$54$, $73$–$78$, $82$–$87$, $91$–$96$, $115$–$120$, $124$–$129$ and $133$–$138$. Thus in this entire range there are no further decks supporting an unrestricted pure equilibrium. The source reported these positive deck sizes by a threshold search. The earlier project pilot reported numerical infeasibility at the other 77 sizes. Here each exclusion follows by integer arithmetic on all possible pure plans. Threshold completeness for arbitrarily large decks remains open. [Source, Table 14](https://zenodo.org/records/24840890) · [Original pilot](raise_pilot_summary.json) · [Exact certificates](bet2_raise6_certificates.txt)

## Proof of the finite test

Each row in the certificate file contains two rational mixed strategies. They were found by a floating-point feasible solution of the repository's continuous relaxation followed by reconstruction of the probabilities as fractions. The verifier reads only the retained fractions. It checks nonnegativity, normalization and the deck length, then computes the worst and best replies on every rank as sums over higher and lower cards. The two bounds agree, certifying the mixed value. The file can be checked on a system without a linear-programming solver.

To test a pure strategy of Player 1 for optimality, fix the certified optimal mixed strategy of Player 2. Let $I_j$ be Player 1's best actions against it at rank $j$ and $J_j$ the support of Player 2 at her rank $j$. A pure strategy is optimal precisely when it chooses from $I_j$ at each rank and every action in $J_j$ minimizes Player 1's return against the candidate at that rank. Indeed the first condition attains the value against the certified opponent and the second makes that opponent a best reply. Conversely each holds at any pair of optimal strategies. Exchange players and the roles of maximizing and minimizing for Player 2's test.

Fix counts for the three actions in a pure plan. Process the ranks from low to high and keep the two counts of its second and third actions in the prefix. The number of first actions follows from the prefix length. A candidate next action in $I_j$, these prefix counts, and the three fixed totals determine every strict lower and upper count for all three actions. In particular they determine whether the conditions on $J_j$ hold. Retain exactly the successors that pass and can still reach the final counts within the remaining best-action sets. The latter pruning uses the forced and allowed numbers of each action in each remaining suffix. Distinct prefixes reaching the same counts have identical future possibilities. Induction therefore gives an exhaustive existence test. All pure deviations have odd terminal payoffs summed over an even number of deals, so an odd summed mixed value also rules out either player's separate pure optimality immediately.

The [standard-library checker](check_bet2_raise6.py) verifies each mixed-value certificate, performs both unrestricted pure tests, and compares the joint existence set with the archived finite table. The mathematical exclusions are independent of the archived infeasibility flags. To print the summed mixed value and both pure-optimality flags at every deck size, run

```sh
python3 research/raises/check_bet2_raise6.py --details
```
