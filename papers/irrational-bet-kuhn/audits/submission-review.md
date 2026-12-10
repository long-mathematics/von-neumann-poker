# Mathematical review of the irrational-bet Kuhn paper

The [six-page manuscript](../irrational-bet-kuhn.pdf) proves the growth theorem for the first player in fixed-bet, distinct-rank, two-player Kuhn poker. The [reviewed TeX](../irrational-bet-kuhn.tex) has SHA-256 `c96a4d379d995fc65b614bbeb2000986e60b7cbd41d9c3b8e5a1ae0a9535a06f`. This record documents an internal AI-assisted review.

| Claim | Check |
| --- | --- |
| Finite equilibrium and action restrictions | Traced the reference calling and post-check probabilities, the three middle-card action gaps and the two outer gaps to Theorem 2 and Lemma 14 of Kulhia and Kuikanmäki. Their Section 12 poses the irrational-bet boundedness question. The estimated quantities use sums over ordered deals. [Original paper](https://doi.org/10.5281/zenodo.24950569) |
| Lower comparison for every pure strategy | A single opening near the response threshold costs a linear amount against the reference defense. If this band contains no openings, opposite responses on its two sides penalize either sign of the imbalance. At each post-check boundary the bounded first difference and the two signs of regret control the boundary payoff. Counting the three types of exceptional cards then determines the high opening count to within order one plus the square root of the loss. |
| Matching upper comparison | Verified legality for displacements of order at most the square root of the deck size, the strictly positive margin between the low opening block and the first boundary, and the reference best response at both fractional boundary cards. The post-check gain is bounded by the area under one arithmetic ramp and the gain at its boundary. |
| Continued fractions | The grid estimate holds in a translated block of consecutive integers. The determinant identity uses the signed convergent error and the phase crosses a half-integer inside each sufficiently late comparison interval. The first denominator above the specified power of the deck size gives both converse upper bounds. Rational fractional-linear changes preserve the exponent here because the cancellation factor divides two. |
| Small-loss deck sizes | Rechecked the bounded subsequence by substituting a convergent denominator and rounding the deck size. For density zero the spacing of distinct counts follows from a positive minimum over a finite set of multiples of the irrational rotation. Each admissible count corresponds to boundedly many decks. |
| Eight-card calculation | At bet $\sqrt2$ the finite equilibrium value summed over deals is $-184+127\sqrt2$. The exact best pure guarantee is $-6$. The new checker enumerates all 6,561 plans directly from terminal payoffs and verifies the plan that checks every card and calls the top four. |

## Reproduction

Run these commands from the repository root.

```bash
python3 research/kuhn/check_loss.py
python3 papers/irrational-bet-kuhn/audits/check_eight_cards.py
make paper
```

The [existing checker](../../../research/kuhn/check_loss.py) verifies the mismatch bound for all 78,732 pure plans on the two finite test games and checks the response costs for 45 constructed block plans. The [eight-card checker](check_eight_cards.py) compares elements of the quadratic field exactly. The comparisons over all irrational bets and unbounded deck sizes follow from the analytic arguments in the manuscript.

The final TeX was compiled with two passes of pdfLaTeX and also with the repository's Tectonic build. The six pdfLaTeX pages were rendered and inspected. The final pdfLaTeX log has no unresolved references, missing citations, or overfull boxes. The finite bounds for rational Kuhn bets and the ordinary distributional classification for von Neumann poker appear in the two earlier papers. [Rational Kuhn paper](https://hexagonmath.org/2612.00994v1) · [Von Neumann paper](https://hexagonmath.org/2612.00995v1)
