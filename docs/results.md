# Results catalogue

This catalogue is the current status index. Earlier overviews in `research/history/` are preserved snapshots. All models below use the source conventions stated in the corresponding note; the finite distinct-card games deal without replacement.

## Two-player Kuhn poker

For every fixed positive rational bet, the first player’s total pure loss is eventually constant on each residue class modulo the source’s $L(b)$. The second player’s is eventually affine on each class modulo $D_2(b)$, zero on the class of 1 and increasing on every other class. The bet-two formulas in source Table 5 hold from the first legal deck in every class. Both players have least common cutoff 3. For arbitrary rational bets, the sharp cutoffs are computable. Player 2 has cutoff 39 at bet 1/2 and 24 at bet 3. [Sharp onsets and proof](../research/kuhn/sharp-onsets.md) · [Rational-bet calculator](../research/kuhn/second_onsets.py). [Project proof of Conjectures 28 and 29](../research/kuhn/rational-periods.md) · [Exact checker](../research/kuhn/check_rational_periods.py) · [Source conjectures](https://zenodo.org/records/24950569)

For each fixed irrational bet, the deck sizes with first-player loss $W_1(n)$ below any fixed bound have natural density zero. Infinitely many deck sizes nevertheless have bounded loss. Combined with Kulhia and Kuikanmäki’s Theorem 27(a) for rational bets, this gives boundedness exactly at rational bets. The proof covers all pure plans, including nonthreshold choices on the post-check branch. [Kuhn proof](../research/kuhn/irrational-loss.md) · [Finite-game source](https://zenodo.org/records/24950569)

For every irrational $b$, the summed loss is $o(n)$ and its logarithmic upper exponent is $2(\mu(b)-1)/(2\mu(b)-1)$, with value one for Liouville bets. The logarithmic lower exponent is zero. The uniform bound $O_b(n^{2/3})$ holds exactly when $b/(2+b)$ has bounded partial quotients. The proof gives matching upper and lower orders for the maximum on the deck intervals associated to each consecutive pair of convergent denominators. [Two-sided estimate and growth theorem](../research/kuhn/exact-growth.md)

## Fixed positive real bet in von Neumann poker, no raises

Primary proof: [main manuscript](../papers/diophantine-distributions/poker_diophantine_distribution.pdf), with [LaTeX source](../papers/diophantine-distributions/poker_diophantine_distribution.tex).

Let $W(n)=n(n-1)(V(n)-V_1(n))$, $Y_n=W(n)/n^{2/3}$, $\alpha=b/(b+2)$, and $P_N=(N-1)^{-1}\sum_{n=2}^N\delta_{Y_n}$.

| Result | Scope and proof location |
|---|---|
| Ordinary empirical convergence iff $b$ is rational; rational limit $\delta_0$ | Theorem 1.2; all $b>0$ |
| $W(n)=o(n)$ | Every irrational $b$; Lemma 3.1 |
| Exact upper power-growth exponent $2(\mu(b)-1)/(2\mu(b)-1)$; lower exponent zero | Theorem 1.1; value one at infinite irrationality exponent |
| $W(n)=O(n^\gamma)\iff q_{k+1}=O(q_k^{\gamma/[2(1-\gamma)]})$ | Every $2/3\le\gamma<1$; Theorem 1.1 |
| No irrational bet has a uniform power smaller than $2/3$ | Theorem 1.1 |
| Quantitative escape at $N_k=q_kq_{k+1}^2$ | Proposition 6.1: bounded mass is $O_{b,M}((q_k/q_{k+1})^{1/3}+q_{k+1}^{-1})$ |
| Complete bounded-type cluster family | Theorem 7.3; diagonal lattice limit set and prefix mixtures |
| Nonconstant local lattice laws under every nontrivial interval of diagonal scaling | Lemma 7.4; arbitrary full-rank lattices and positive cost coefficients |
| Common exact $z^{3/2}$ lower tail for bounded type | Corollary 7.6; positive interval of validity, endpoint not claimed optimal in this generality |

The finite-game dependencies are the source's Theorem 15 and Lemma 27. The manuscript supplies the asymptotic proofs, including rational Möbius invariance of the irrationality exponent. These are analytic results; no numerical scan is a premise.

## Effective algebraic-bet bounds

Proof and explicit constants: [effective algebraic bets](../research/diophantine-extensions/effective_algebraic_bets.md).

For any irrational bet, a supplied lower bound $\Vert q\alpha\Vert\ge K^{-1}q^{-1-\eta}$ gives an explicit all-deck constant for $W(n)\le Cn^{2(1+\eta)/(3+2\eta)}$. The proof quantifies the existing convergent-block construction and handles the small decks using the no-bet candidate.

Assuming the announced effective Roth proposition in the identified `EffectiveRoth.lean` statement file, every positive algebraic irrational bet satisfies

```math
W(n)\le C_{b,m}n^{(2m+4)/(3m+5)},\qquad
V(n)-V_1(n)\le2C_{b,m}n^{-(4m+6)/(3m+5)}
\quad(m\ge0,\ n\ge2),
```

where the constants and value-error cutoffs are explicitly computable from a minimal polynomial and an isolating interval for the bet. In particular, $O(n^{2/3+\varepsilon})$ has effective constants for every $\varepsilon>0$.

**Status:** the transfer is proved; the general algebraic effectivity conclusion assumes the announced Roth statement, whose supplied proof is `sorry`. The note records the exact statement, threshold, source hashes, and dependency. For quadratic bets, an elementary polynomial estimate gives the effective $O(n^{2/3})$ endpoint unconditionally. The addition does not establish bounded partial quotients or the endpoint for higher-degree algebraic bets, or any new empirical law.

The [balanced transfer](../research/diophantine-extensions/balanced_algebraic_bounds.md) bounds the constant by $2A_b M K^{2/(3+2\eta)}$. In every degree $d\ge2$ it gives the unconditional effective exponent $2(d-1)/(2d-1)$, with exact example cutoffs for the square and cube roots of two.

## Logarithmic growth, metric spectrum, and nonperiodic laws

Proofs: [metric extensions](../research/diophantine-extensions/metric_extensions.md) and [bounded-type logarithmic laws](../research/diophantine-extensions/bounded_type_logarithmic_laws.md). These extend the main manuscript; the original PDF remains the source for its stated theorems.

For every irrational bet and every $\eta\ge0$,

```math
W(n)=O\!\left(n^{2/3}(\log n)^\eta\right)
\iff q_{k+1}=O\!\left(q_k(\log q_k)^{3\eta/2}\right)
\iff\inf_{q\ge2}q(\log q)^{3\eta/2}\|q\alpha\|>0.
```

The exact second-order exponent is

```math
\limsup_n\frac{\log(1+Y_n)}{\log\log n}
=\frac23\limsup_k\frac{\log(q_{k+1}/q_k)}{\log\log q_k},
```

with infinity allowed. For Lebesgue-almost every positive bet, simultaneously for every real $\eta$, the logarithmic bound holds exactly when $\eta>2/3$. In particular, the bound at $\eta=2/3$ fails, and the second-order exponent equals $2/3$. These are envelope statements; they do not assert pointwise asymptotics or empirical convergence.

Let $G(b)=\limsup_n\log(1+W_b(n))/\log n$. In every nonempty open interval $I\subset(0,\infty)$,

```math
\dim_H\{b\in I:G(b)=\gamma\}
=\dim_H\{b\in I:G(b)\ge\gamma\}
=\frac{4(1-\gamma)}{2-\gamma}
\quad(2/3\le\gamma<1).
```

At $\gamma=1$ both dimensions are zero. The metric inputs are the classical Khintchine theorem and the exact irrationality-exponent dimension theorem; their attribution and primary references are given in the note.

For bounded-type bets define

```math
\mathcal L_N=\frac1{H_N}\sum_{n=2}^N\frac1n\delta_{Y_n},
\quad H_N=\sum_{n=2}^N\frac1n,
\quad\rho_T=\frac1T\int_0^T\delta_{g_{e^t}L_\alpha}\,dt.
```

The complete logarithmic-law cluster set is

```math
\left\{\int\mu_{\Lambda,b}\,d\rho(\Lambda):
\rho\in\mathrm{Acc}(\rho_T)\right\}.
```

Convergence of the lattice occupation measures is sufficient for a logarithmic poker law. The exact criterion is that all displayed mixtures coincide; injectivity of the mixture map is not assumed. An explicit counterexample has

```math
\alpha=[0;1^{L_1},2^{L_2},1^{L_3},2^{L_4},\ldots],
\qquad L_j=2^{2^j},\qquad b=\frac{2\alpha}{1-\alpha}.
```

Its partial quotients are bounded, but its logarithmic empirical distributions have two distinct subsequential limits. The proof uses explicit continued-fraction shadowing and exact first-overlap geometry. The [noncompact transfer](../research/diophantine-extensions/haar_logarithmic_law.md) now gives the logarithmic law for almost every positive bet. Along any subsequence with a probability limit for the lattice occupation measures, the limit is the corresponding mixture. For almost every bet the mixing measure is Haar probability. This weak convergence also gives convergence of the logarithmic CDF at every threshold.

## Quadratic irrational refinements

Proof: [quadratic distribution theorem](../research/quadratic-bets/quadratic_bet_distribution_theorem.md). The general paper subsumes quadratic nonconvergence, but the following additional conclusions remain specific contributions of the quadratic notes:

- A fixed arithmetic lattice and a periodic parametrization of local laws by logarithmic scale.
- All ordinary prefix subsequential laws as explicit one-dimensional mixtures.
- Existence of a logarithmically weighted empirical law.
- An arithmetic norm-form expression for the exact common-tail endpoint.

For $b=\sqrt2$, the endpoint satisfies

```math
\delta_*^3=\frac{27(27\sqrt2-38)}{56}.
```

- An exact field-arithmetic certificate distinguishing two phase CDFs at $z=47/100$; the corresponding set of deck sizes has no natural density, while its logarithmic density exists.

The retained 40-million-deck sweep uses a stable proxy for the loss and long-double arithmetic. Its role is numerical illustration. The exact certificate and analytic transfer argument establish the theorem.

## Finite Newman poker

The opening bets are integers $1,\ldots,b$, with no raises. These conclusions use the source's Theorem 45 and the scalar identities proved in the notes.

Proofs: [value, correction, and saturation](../research/newman/newman_extension_notes.md); [exact leading constant](../research/newman/newman_leading_constant.md); [pure optimal second-player strategies](../research/newman/newman_pure_player2_notes.md).

- Exact lattice representation of the value and a four-candidate formula using $O(b)$ rational arithmetic operations. This is an arithmetic-operation statement, not a linear bit-complexity claim.
- For every integer cap $b\ge2$, the periodic correction is nonpositive, vanishes exactly in residues $0,1$ modulo the source's period, and is invariant under $n\mapsto1-n$ modulo that period.

The exact bet-saturation cutoff gives the asymptotic least sufficient cap

```math
b_{\mathrm{sat}}(n)\sim\sqrt{\frac3{\pi^2-9}}\sqrt n.
```

- Strict approach to the continuous integer-bet limit with error $\Theta(n^{-3/2})$ for the unlimited-cap finite game.

The sharper asymptotic holds with $u=3/(4\pi^2-36)$ and $V_\infty=1-u$.

```math
V_\infty-V(n,\infty)
\sim Cn^{-3/2},\qquad
C=\frac{(\sqrt2-1)\zeta(3/2)\sqrt u}{\pi}
=0.3198746222940454094\ldots.
```

The proof reduces optimization to a bounded remainder and evaluates the scaling limit of an infinite rounding energy. It uses positive integer bets and stabilization of finite caps.

- Complete classification of Player 2's separate pure optimality for all integer caps $b\ge2$, including the exceptional pairs $(b,n)=(2,5),(3,9),(4,14)$ and the two-card game.

For example, when $b=2$, Player 2 has a pure optimal strategy exactly for

```math
n\in\{2,5\}\quad\text{or}\quad n\bmod41\in\{0,1,7,14,21,28,35\}.
```

The notes contain the proofs and finite reductions. Two standard-library checkers independently compare the formulas with the source objective and reproduce exact certificates. Player 1's separate pure-optimality classification remains open here.

## Three-player threshold-equilibrium densities

Proof: [density theorem](../research/three-player/three_player_density.md), using the source's Theorems 77–78 and Corollary 79. This counts deck sizes supporting the specified family in which Player 1 bets below and above two thresholds and both callers use the same upper threshold.

Let $A,B,C$ be the continuous thresholds, and put

```math
L=(2b+3)C-b,\qquad
K=(2b+3)A+\frac{L(b+3)C}{3A}+\frac{bB}{3B-C}.
```

If $1,A,B,C$ are rationally independent, the natural density is exactly

```math
d_b=\frac{(2b+3)A}{K}.
```

Degree-eight irreducibility certificates establish the hypothesis for $b=1,2,3,4$. The respective densities are approximately $0.0824268668$, $0.0451085084$, $0.0258034439$, and $0.0157239807$. Analytic dependence on the bet proves the formula for all positive bets outside a countable exceptional set.

The proof includes bounded deviations of every sufficiently large finite equilibrium and injectivity of the limiting parallelepiped modulo the integer lattice. It does not classify other pure equilibrium forms or settle the exceptional parameters. The [checker](../research/three-player/verify_three_player_density.py) reconstructs the four polynomials and their finite-field certificates.

## Dependent continuous hands

For the Farlie–Gumbel–Morgenstern density $1+\theta(1-2x)(1-2y)$ with $0<\theta\le1$ and $b>0$, the source's parameter $\mu$ is strictly negative. The proof establishes the stronger endpoint inequality

```math
b(1-m_2)>(b+2)m_1.
```

The calling probability on the middle interval is consequently strictly above $1/(b+1)$, with its unique maximum at $1/2$. See [the sign proof](../research/dependent-hands/fgm_positive_sign_proof.md).

For negative dependence, write $q=-\theta$. The [transition theorem](../research/dependent-hands/negative_fgm_transition.md) proves that a lowest-hand transition exists for every $b>0$, and every transition lies in

```math
\sqrt2-1< q<1.
```

Exact elimination and Sturm certificates prove uniqueness for bets 1 and 2:

```math
q_c(1)=0.669003112286528044\ldots,\qquad
q_c(2)=0.583941121752823257\ldots.
```

The retained integer polynomial, rational guard intervals, Sturm signs, and rational root enclosures are independently recomputed by the [verification program](../research/dependent-hands/verify_fgm_b1_b2.py). Analytic existence supplies a physical zero; the single eliminant root in the entire physical guard interval then establishes uniqueness without assuming every elimination root is physical. Uniqueness for every positive bet remains open.

The [polynomial-copula notes](../research/dependent-hands/dependent_hands_research_notes.md) contain further exact density/correlation calculations and a sparse numerical LP. For that richer polynomial-copula family, the grid calculations remain exploratory evidence for continuum phases and necessary mixing.

## Games with one raise

The [raise notes](../research/raises/raise_search_notes.md) prove the sparse unrestricted pure-equilibrium MILP formulation and two partial canonicalization lemmas. The supplied positive profiles are checked using exact ordered-deal payoffs. Two concrete certificates are retained, with portable LP models.

The 139-instance pilot is an aggregate numerical record. Solver-reported infeasibility has no independent exact certificate. Existence of a canonical threshold equilibrium whenever any pure equilibrium exists remains open.
