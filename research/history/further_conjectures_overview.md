# Four further resolutions in finite poker

> **Historical overview.** Consult the [current results catalogue](../../docs/results.md) for the final distribution paper and the canonical locations of companion results.

Research notes, 5 December 2026.

Source: Jaakko Kulhia and Jari Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker*, [Zenodo record 24840890](https://zenodo.org/records/24840890), especially Sections 23.1, 23.3 and 23.4. The results below are deductions from the exact formulas in that version of the paper. They are not claims of publication priority and have not been formalized in Lean.

## 1. Ordinary empirical distributions: a complete dichotomy

In the distinct-card, no-raise model with fixed positive real bet $b$, let

```math
W_1(n)=n(n-1)(V(n)-V_1(n)),\qquad Y_n=W_1(n)/n^{2/3},
```

where $V$ is the mixed-strategy value and $V_1$ is the first player's best guaranteed value when he must use a pure strategy. Put

```math
P_N=\frac1{N-1}\sum_{n=2}^N\delta_{Y_n}.
```

Then

```math
\boxed{P_N\text{ converges weakly to a probability measure if and only if }b\in\mathbb{Q}.}
```

For rational bets the limit is $\delta_0$. For irrational bets, put $\alpha=b/(b+2)$ and let $q_k$ be its continued-fraction denominators.

- If the partial quotients are bounded, the $Y_n$ are bounded, but the empirical laws have distinct subsequential limits. The proof uses compact scaled lattices, a moving-basis Fourier argument, and a geometric first-overlap invariant that cannot be constant under diagonal deformation.
- If the partial quotients are unbounded, take a subsequence with $q_{k+1}/q_k\to\infty$ and $N_k=q_kq_{k+1}^2$. For every fixed $M<\infty$,

```math
P_{N_k}([0,M])\longrightarrow0.
```

Thus an entire subsequence of prefix laws escapes to infinity. This is stronger than the existence of exceptional large values.

For quadratic irrational bets the additional structure is a periodic family of scale-dependent laws and an existing logarithmically weighted law, as established in the companion quadratic-distribution notes. The present result rules out the ordinary counting law for every irrational bet, including nonquadratic numbers. It does not assert a logarithmic law for every irrational bet.

Complete proof: [irrational_growth_and_distribution_theorem.md](irrational_growth_and_distribution_theorem.md), Sections 5–8.

## 2. Sharp Diophantine growth classification

For every irrational $b>0$,

```math
\boxed{W_1(n)=o(n).}
```

If $\mu=\mu(\alpha)$ is the irrationality exponent, then

```math
\boxed{\limsup_{n\to\infty}\frac{\log(1+W_1(n))}{\log n}
=\frac{2(\mu-1)}{2\mu-1}.}
```

The right side is interpreted as $1$ for $\mu=\infty$. The liminf of the same logarithmic ratio is $0$, using the bounded subsequences proved in the source.

There is also an exact criterion for every uniform power bound. For $2/3\le\gamma<1$ and $a=\gamma/[2(1-\gamma)]$,

```math
\boxed{W_1(n)=O(n^\gamma)
\iff q_{k+1}=O(q_k^a)
\iff \inf_{q\ge1}q^a\|q\alpha\|>0.}
```

In particular,

```math
W_1(n)=O(n^{2/3})\iff\alpha\text{ is badly approximable}.
```

The proof has two elementary inputs beyond the source's exact finite-game formula:

1. For every sufficiently large convergent denominator $q_k$ and $n\ge C_bq_k$,

```math
W_1(n)\le C_b(q_k^2+n/q_k).
```

2. On $N_k\le n\le2N_k$, where $N_k=q_kq_{k+1}^2$, the loss is $O_b(q_{k+1}^2)$ for every $n$ and at least $c_bq_{k+1}^2$ for a subset of $(1/2+o(1))N_k$ integers.

The second statement comes from an integer determinant identity. These are bounds on an upper envelope and on many excursions, not a pointwise two-sided asymptotic: bounded-loss subsequences remain possible.

Complete proof: [irrational_growth_and_distribution_theorem.md](irrational_growth_and_distribution_theorem.md), Sections 1–4.

## 3. The positive-dependence sign conjecture

For the Farlie–Gumbel–Morgenstern density

```math
h(x,y)=1+\theta(1-2x)(1-2y),\qquad0<\theta\le1,
```

the parameter $\mu$ in Theorem 41 is strictly negative for every $b>0$. This resolves the explicit sign question in Section 23.3. In fact,

```math
\boxed{b(1-m_2)>(b+2)m_1.}
```

The short proof defines $a=m_1$, $h=1-m_2$,

```math
f(t)=\frac{\lambda}{b+1}[1+\theta(1-2t)^2]^{-3/2},\qquad
H(t)=t+\int_t^{1/2}f(x)\,dx.
```

The source's parameter bounds give $0<f<1$, so $H$ is strictly increasing. Its first endpoint equation becomes $bH(h)=(b+2)H(a)$, implying $h>a$ and the stronger displayed endpoint inequality. Since $t(1-t)$ increases on $(0,1/2)$, the formula for $\mu$ has negative numerator and positive denominator.

The caller's middle-interval calling probability is therefore strictly above $1/(b+1)$ and has its unique maximum at $1/2$.

Complete proof: [fgm_positive_sign_proof.md](../dependent-hands/fgm_positive_sign_proof.md). The separate conjecture about a unique transition for negative dependence is not resolved here.

## 4. Pure optimal play by Player 2 in Newman's model

In Newman's model the first player can bet any integer in $\lbrace 1,\ldots,b\rbrace $, with $b\ge2$. Define

```math
T_s=\frac{(s+1)(s+2)}2,\qquad H_b=\operatorname{lcm}(T_1,\ldots,T_b),\qquad
u_b=\left(1+\sum_{s=1}^bT_s^{-2}\right)^{-1},
```

and reduce $H_b/u_b=P_b/Q_b$ to lowest terms. Player 2 has a pure optimal strategy exactly when at least one of the following holds:

- $n=2$;
- $(b,n)\in\lbrace (2,5),(3,9),(4,14)\rbrace $;
- there is an integer $q$ with $0\le Q_bn-P_bq\le Q_b$.

The last condition is equivalent to

```math
n\bmod P_b\in\{Q_b^{-1}j\bmod P_b:0\le j\le Q_b\}.
```

These are $Q_b+1$ distinct residue classes. A pure strategy in the canonical classes calls bet $s$ with the highest $2H_bq/(s+2)$ cards. This characterizes pure optimal play by the second player separately; it does not require the first player to have a pure optimal strategy.

For $b=2$, $H_b=6$, $u_b=36/41$, so $P_b=41$ and $Q_b=6$. The complete answer is

```math
\boxed{n\in\{2,5\}\quad\text{or}\quad n\bmod41\in\{0,1,7,14,21,28,35\}.}
```

The proof compresses the calling strategy to one scalar, applies the exact lattice objective developed in the earlier Newman notes, and reduces all noncanonical possibilities to finitely many integer levels. The remaining comparisons use rational arithmetic.

Complete proof: [newman_pure_player2_notes.md](../newman/newman_pure_player2_notes.md). The proof includes its own derivation of the scalar hinge identity and the complete finite reduction. The executable certificate is [newman_pure_player2_check.py](../newman/newman_pure_player2_check.py); [newman_pure_player2_verification.json](../newman/newman_pure_player2_verification.json) records the successful run. It checks 25 finite-reduction levels, 165 cardwise witness/cap comparisons, 401 independent original-objective and integer-threshold comparisons, and 44 canonical strategies, all using exact arithmetic. The background file [newman_extension_notes.md](../newman/newman_extension_notes.md) contains the earlier correction and saturation results.

## Computational role and unresolved directions

The distribution, growth and positive-dependence results are analytic proofs. The Newman classification uses a finite exact certificate, small enough for ordinary Python; no workstation-scale computation is a premise. No workstation-scale computation is a premise of these results.

Good remaining targets for exact optimization and symbolic verification include the first player's separate pure optimality in Newman's model; the unique transition for negative FGM dependence; and pure equilibria with raises outside the threshold order assumed in the source. Those remain open in these notes.
