# Results catalogue

This catalogue is the current status index. Earlier overviews in `research/history/` are preserved snapshots. All models below use the source conventions stated in the corresponding note; the finite distinct-card games deal without replacement.

## Fixed positive real bet, no raises

Primary proof: [main manuscript](../papers/diophantine-distributions/poker_diophantine_distribution.pdf), with [LaTeX source](../papers/diophantine-distributions/poker_diophantine_distribution.tex).

Let $W(n)=n(n-1)(V(n)-V_1(n))$, $Y_n=W(n)/n^{2/3}$, $\alpha=b/(b+2)$, and $P_N=(N-1)^{-1}\sum_{n=2}^N\delta_{Y_n}$.

| Result | Scope and proof location |
|---|---|
| Ordinary empirical convergence iff $b$ is rational; rational limit $\delta_0$ | Theorem 1.2; all $b>0$ |
| $W(n)=o(n)$ | Every irrational $b$; Lemma 3.1 |
| Exact upper logarithmic exponent $2(\mu(b)-1)/(2\mu(b)-1)$; lower exponent zero | Theorem 1.1; value one at infinite irrationality exponent |
| $W(n)=O(n^\gamma)\iff q_{k+1}=O(q_k^{\gamma/[2(1-\gamma)]})$ | Every $2/3\le\gamma<1$; Theorem 1.1 |
| No irrational bet has a uniform power smaller than $2/3$ | Theorem 1.1 |
| Quantitative escape at $N_k=q_kq_{k+1}^2$ | Proposition 6.1: bounded mass is $O_{b,M}((q_k/q_{k+1})^{1/3}+q_{k+1}^{-1})$ |
| Complete bounded-type cluster family | Theorem 7.3; diagonal lattice limit set and prefix mixtures |
| Nonconstant local lattice laws under every nontrivial interval of diagonal scaling | Lemma 7.4; arbitrary full-rank lattices and positive cost coefficients |
| Common exact $z^{3/2}$ lower tail for bounded type | Corollary 7.6; positive interval of validity, endpoint not claimed optimal in this generality |

The finite-game dependencies are the source's Theorem 15 and Lemma 27. The manuscript supplies the asymptotic proofs, including rational Möbius invariance of the irrationality exponent. These are analytic results; no numerical scan is a premise.

## Quadratic irrational refinements

Proof: [quadratic distribution theorem](../research/quadratic-bets/quadratic_bet_distribution_theorem.md). The general paper subsumes quadratic nonconvergence, but the following additional conclusions remain specific contributions of the quadratic notes:

- A fixed arithmetic lattice and a periodic parametrization of local laws by logarithmic scale.
- All ordinary prefix subsequential laws as explicit one-dimensional mixtures.
- Existence of a logarithmically weighted empirical law.
- An arithmetic norm-form expression for the exact common-tail endpoint.
- For $b=\sqrt2$, the endpoint

  ```math
  \delta_*^3=\frac{27(27\sqrt2-38)}{56}.
  ```

- An exact field-arithmetic certificate distinguishing two phase CDFs at $z=47/100$; the corresponding set of deck sizes has no natural density, while its logarithmic density exists.

The retained 40-million-deck sweep uses a stable proxy for the loss and long-double arithmetic. Its role is numerical illustration. The exact certificate and analytic transfer argument establish the theorem.

## Finite Newman poker

The opening bets are integers $1,\ldots,b$, with no raises. These conclusions use the source's Theorem 45 and the scalar identities proved in the notes.

Proofs: [value, correction, and saturation](../research/newman/newman_extension_notes.md); [pure optimal second-player strategies](../research/newman/newman_pure_player2_notes.md).

- Exact lattice representation of the value and a four-candidate formula using $O(b)$ rational arithmetic operations. This is an arithmetic-operation statement, not a linear bit-complexity claim.
- For every integer cap $b\ge2$, the periodic correction is nonpositive, vanishes exactly in residues $0,1$ modulo the source's period, and is invariant under $n\mapsto1-n$ modulo that period.
- Exact finite-deck bet-saturation cutoff and the asymptotic least sufficient cap

  ```math
  b_{\mathrm{sat}}(n)\sim\sqrt{\frac3{\pi^2-9}}\sqrt n.
  ```

- Strict approach to the continuous integer-bet limit with error $\Theta(n^{-3/2})$ for the unlimited-cap finite game.
- Complete classification of Player 2's separate pure optimality for all integer caps $b\ge2$, including the exceptional pairs $(b,n)=(2,5),(3,9),(4,14)$ and the two-card game.

For example, when $b=2$, Player 2 has a pure optimal strategy exactly for

```math
n\in\{2,5\}\quad\text{or}\quad n\bmod41\in\{0,1,7,14,21,28,35\}.
```

The notes contain the proofs and finite reductions. Two standard-library checkers independently compare the formulas with the source objective and reproduce exact certificates. Player 1's separate pure-optimality classification remains open here.

## Dependent continuous hands

For the Farlie–Gumbel–Morgenstern density $1+\theta(1-2x)(1-2y)$ with $0<\theta\le1$ and $b>0$, the source's parameter $\mu$ is strictly negative. The proof establishes the stronger endpoint inequality

```math
b(1-m_2)>(b+2)m_1.
```

The calling probability on the middle interval is consequently strictly above $1/(b+1)$, with its unique maximum at $1/2$. See [the sign proof](../research/dependent-hands/fgm_positive_sign_proof.md).

The [polynomial-copula notes](../research/dependent-hands/dependent_hands_research_notes.md) contain further exact density/correlation calculations and a sparse numerical LP. Claims about continuum equilibrium phases or necessary mixing beyond the proved sign theorem remain exploratory.

## Games with one raise

The [raise notes](../research/raises/raise_search_notes.md) prove the sparse unrestricted pure-equilibrium MILP formulation and two partial canonicalization lemmas. The supplied positive profiles are checked using exact ordered-deal payoffs. Two concrete certificates are retained, with portable LP models.

The 139-instance pilot is an aggregate numerical record. Solver-reported infeasibility has no independent exact certificate. Existence of a canonical threshold equilibrium whenever any pure equilibrium exists remains open.
