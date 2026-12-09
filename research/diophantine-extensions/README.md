# Diophantine refinements

These notes extend the [main distribution and growth manuscript](../../papers/diophantine-distributions/poker_diophantine_distribution.pdf) for the two-player distinct-card game with a fixed positive bet and no raises. The finite-game reduction comes from Kulhia and Kuikanmäki, [*Solutions to Twenty-Eight Problems on von Neumann Poker*](https://zenodo.org/records/24840890), Theorem 15 and Lemma 27.

Write $W_b(n)=n(n-1)(V(n)-V_1(n))$, $Y_n=W_b(n)/n^{2/3}$, and $\alpha=b/(b+2)$. Here $V(n)$ is the mixed-strategy value, and $V_1(n)$ is the first player's best guaranteed value under a pure-strategy restriction.

## Effective algebraic bets

[Effective algebraic bets from the announced Roth statement](effective_algebraic_bets.md) proves an explicit transfer from a supplied lower bound $\Vert q\alpha\Vert\ge K^{-1}q^{-1-\eta}$ to an all-deck bound for $W_b(n)$. Assuming the exact announced effective Roth proposition, it gives computable constants with

```math
W_b(n)\le C_{b,m}n^{(2m+4)/(3m+5)}
\quad(m\ge0,\ n\ge2)
```

for every positive algebraic irrational bet. These exponents decrease to $2/3$, giving effective $O(n^{2/3+\varepsilon})$ for every positive accuracy parameter and an explicit cutoff for any requested value error. The note handles small denominators and small decks without a finite search. Its algebraic application is conditional on the supplied statement-only Roth announcement; the continued-fraction transfer and the quadratic endpoint are unconditional.

The [balanced transfer](balanced_algebraic_bounds.md) also gives an unconditional effective exponent $2(d-1)/(2d-1)$ in degree $d$ and exact rational examples.

## Growth and metric refinements

[Logarithmic growth bounds and the Hausdorff spectrum](metric_extensions.md) proves, for every irrational bet and every $\eta\ge0$,

```math
W_b(n)=O_{b,\eta}\!\left(n^{2/3}(\log n)^\eta\right)
\quad\Longleftrightarrow\quad
q_{k+1}=O_{b,\eta}\!\left(q_k(\log q_k)^{3\eta/2}\right)
\quad\Longleftrightarrow\quad
\inf_{q\ge2}q(\log q)^{3\eta/2}\Vert q\alpha\Vert>0.
```

It also gives the exact second-order logarithmic exponent. Applying Khintchine's theorem yields the almost-everywhere critical envelope:

```math
W_b(n)=O_{b,\eta}\!\left(n^{2/3}(\log n)^\eta\right)
\quad\Longleftrightarrow\quad \eta>\frac23
\qquad\text{for almost every }b>0.
```

Here $\Vert x\Vert$ denotes distance to the nearest integer. The endpoint $\eta=2/3$ fails. For the power growth exponent $G(b)=\limsup_{n\to\infty}\log(1+W_b(n))/\log n$, the exact level and superlevel dimensions on every nonempty open interval $I\subset(0,\infty)$ are

```math
\dim_H\lbrace b\in I:G(b)=\gamma\rbrace
=\dim_H\lbrace b\in I:G(b)\ge\gamma\rbrace
=\frac{4(1-\gamma)}{2-\gamma},
\qquad \frac23\le\gamma<1.
```

The dimension is zero at $\gamma=1$. The proof attributes the classical metric results to Khintchine, Jarník–Besicovitch, and Güting; the new conclusion is their transfer to this poker loss.

## Logarithmic distributions

[Logarithmic laws for bounded-type bets](bounded_type_logarithmic_laws.md) identifies the complete cluster family of

```math
\mathcal L_N=\frac1{H_N}\sum_{n=2}^N\frac1n\delta_{Y_n},
\qquad H_N=\sum_{n=2}^N\frac1n,
```

as mixtures of the affine-lattice cost laws against the occupation limits of the diagonal lattice orbit. Convergence of the occupation measures is sufficient for a logarithmic law. The exact criterion is equality of all their cost-law mixtures.

The note also constructs an explicit nonquadratic bounded-type bet whose logarithmic empirical measures do not converge. Alternating, rapidly lengthening continued-fraction blocks of ones and twos produce two distinct subsequential laws. Thus the [quadratic logarithmic law](../quadratic-bets/quadratic_bet_distribution_theorem.md) does not extend to all bounded-type bets without an additional dynamical condition.

## Status and further questions

The metric and bounded-type logarithmic notes contain analytic proofs. The effective algebraic-bet note explicitly separates its proved transfer from its announced external input. These companion notes require no optimization run or numerical certificate, and they leave the main manuscript unchanged. Growth envelopes and empirical distributions are separate assertions.

The [Haar logarithmic law](haar_logarithmic_law.md) extends the transfer to every subsequence with a probability occupation limit. It gives the Haar mixture for almost every bet. The [cusp theorem](cusp_loss.md) identifies both parts of escaping mass and the exact logarithmic tightness criterion. Unbounded-moment convergence and quantitative estimates remain further questions.
