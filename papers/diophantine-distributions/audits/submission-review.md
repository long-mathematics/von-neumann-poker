# Pre-submission review of the Diophantine poker manuscript

9 December 2026. This internal review covers the [complete manuscript](../poker_diophantine_distribution.tex) at SHA-256 `7784d119d4b7ecd898ae8ac9e0ede6231a6e281ed487cbcbeb48049f017f60f1`. I found no unresolved error in the growth theorem, the ordinary empirical-law dichotomy, or the common lower-tail formula. The asymptotic proofs await external review and formal verification.

## Mathematical checks

- **Finite-game input.** The admissible strip, both cost branches, the option of never betting, and the range of validity of the bounded correction match Theorem 15 and Lemma 27 of Kulhia and Kuikanmäki. Their Theorem 16 gives boundedness for rational bets and the two-thirds scale for badly approximable bets. Their §23.1 states the ordinary distribution and unbounded-type growth questions addressed here. [Source preprint](https://doi.org/10.5281/zenodo.24840890)
- **Growth and escape.** A block of a convergent denominator’s length supplies a feasible near-grid strategy. The integer determinant bound gives excursions on a proportion tending to one half of a specific interval. For adjacent convergent denominators $q,q'$, the excursion interval is $[qq'^2,2qq'^2]$. For escape over the whole prefix ending at $qq'^2$, discarding the first $q^2q'$ indices and counting a slowly advancing rotation gives the claimed probability bound. I checked both directions of the uniform power criterion, the infinite irrationality exponent case, and the distinction between bounded-loss subsequences and prefix escape. [Earlier growth audit](audit_growth.md) · [Finite-game and escape audit](audit_escape_source.md)
- **Bounded type.** Consecutive convergents give bounded basis matrices and inverses. Every fixed nonzero dual frequency has its first coordinate bounded away from zero, yielding a geometric sum of order $N^{1/3}$ over a prefix of length $N$. This identifies the affine-lattice cluster laws. Strict nesting of the cost sublevel sets and the explicit first-contact threshold detect changes in the local law. Differentiating the prefix mixture transfers those changes to the family of prefix laws. Integrating the area below first contact gives the stated common small-tail coefficient. [Bounded-type audit](audit_bounded_distribution.md)

The submission text clarifies that all bounded-type prefix laws have supports contained in a common compact interval. It also explains why the rational change of variable between the bet and the rotation parameter preserves bounded type. Bibliographic checks covered [von Neumann and Morgenstern, §19](https://press.princeton.edu/books/ebook/9781400829460/theory-of-games-and-economic-behavior-pdf), the [finite-deck study](https://doi.org/10.1007/s00283-025-10420-2), [Hardy and Wright, chapters X–XI](https://academic.oup.com/book/54489), and the related [lattice treatment of rotation gaps](https://doi.org/10.4169/amer.math.monthly.124.8.741).

## Replaying the independent checks

With Python 3 and SymPy installed, run `python check_submission.py` in this directory. The [replay script](check_submission.py) performs three separate checks.

| Arithmetic | What was checked |
| --- | --- |
| Exact rational | Exhaustive first-player opening sets against card-by-card best replies agree with the scalar reduction in all 48 games formed by six bets and decks of size 2 through 9. All three cost inequalities hold for the 234 admissible pairs in these games. |
| Symbolic | SymPy recovers both cost polynomials from the original payoff and verifies their scaled leading coefficients and the vanishing first-order inverse-scale term. |
| Floating point | Direct constrained maximization of a concave quadratic reproduces the contact threshold for 513 choices of cost parameters and displacements, including both coordinate axes and equal slopes. The maximum crosses the target on the two sides of the threshold. |

The replay checks arithmetic identities and sample instances. The manuscript gives the arguments over all deck sizes and all irrational bets. Publication priority beyond the cited literature was outside the scope of this review.
