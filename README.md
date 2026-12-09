# Finite poker games

Research by **Christopher D. Long** on von Neumann, Kuhn, and Newman poker with finite decks, including the cost of deterministic play, Diophantine approximation, dependent hands, and games with raises.

The starting point is Jaakko Kulhia and Jari Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker* (4 December 2026), [Zenodo record 24840890](https://zenodo.org/records/24840890). Source theorems are attributed separately from the deductions developed here. The repository contains analytic proofs, exact finite certificates, numerical illustrations, and explicitly identified open questions.

## Start here

- **Main paper:** [Diophantine growth and empirical distributions of pure-strategy loss in finite poker](papers/diophantine-distributions/poker_diophantine_distribution.pdf) · [standalone LaTeX](papers/diophantine-distributions/poker_diophantine_distribution.tex).
- **All results and their status:** [results catalogue](docs/results.md).
- **Reproduction:** [build and verification commands](docs/reproduction.md).
- **Remaining questions:** [open problems](docs/open-problems.md).
- **Attribution and history:** [sources and provenance](docs/provenance.md).

## Irrational bets in Kuhn poker

In Kuhn poker, the second player can bet after an opening check. For every irrational fixed bet, the first player’s loss from playing a pure strategy, summed over the ordered deals, exceeds every fixed threshold on a set of deck sizes of density one. It returns to a bounded range infinitely often. The proof bounds the cost of mismatching bluffs and value bets even when the first player optimizes every decision after a check. [Proof and bounded-subsequence construction](research/kuhn/irrational-loss.md) · [Kuhn source and open question](https://zenodo.org/records/24950569)

## Distribution and exact growth in von Neumann poker

Fix a positive real bet $b$. In the distinct-card game without raises, let $V(n)$ be the mixed-strategy value and $V_1(n)$ the first player's best guaranteed value when that player must use a pure strategy. Define

```math
W_1(n)=n(n-1)(V(n)-V_1(n)),\qquad
Y_n=\frac{W_1(n)}{n^{2/3}},\qquad
P_N=\frac1{N-1}\sum_{n=2}^{N}\delta_{Y_n}.
```

**Ordinary empirical distributions converge exactly for rational bets:**

```math
P_N\Longrightarrow\text{a probability law on }[0,\infty)
\quad\Longleftrightarrow\quad b\in\mathbb{Q}.
```

The rational limit is $\delta_0$. For bounded-type irrational bets, the laws have a common compact support and distinct subsequential limits, all described by an explicit lattice formula. For unbounded type, entire prefix laws escape every bounded interval along suitable continued-fraction scales.

**For every irrational bet,** $W_1(n)=o(n)$ and

```math
\limsup_{n\to\infty}\frac{\log(1+W_1(n))}{\log n}
=\frac{2(\mu(b)-1)}{2\mu(b)-1},
\qquad
\liminf_{n\to\infty}\frac{\log(1+W_1(n))}{\log n}=0,
```

where $\mu(b)$ is the irrationality exponent and the fraction is interpreted as $1$ when $\mu(b)=\infty$.

Put $\alpha=b/(b+2)$ and let $q_k$ be its convergent denominators. For $2/3\le\gamma<1$, with $a=\gamma/[2(1-\gamma)]$,

```math
W_1(n)=O(n^\gamma)
\iff q_{k+1}=O(q_k^a)
\iff \inf_{q\ge1}q^a\|q\alpha\|>0.
```

In particular, the bound $O(n^{2/3})$ holds exactly for bounded partial quotients. No irrational bet admits a smaller uniform power. The main paper also proves a quantitative escape estimate and an exact common $z^{3/2}$ lower tail for bounded-type bets.

### Effective algebraic bets

The [effective algebraic-bet theorem](research/diophantine-extensions/effective_algebraic_bets.md) makes the forward continued-fraction criterion explicit. Assuming the announced effective Roth statement, every positive algebraic irrational bet has computable constants $C_{b,m}$, for integers $m\ge0$, such that

```math
W_1(n)\le C_{b,m}n^{(2m+4)/(3m+5)},\qquad
V(n)-V_1(n)\le2C_{b,m}n^{-(4m+6)/(3m+5)}
\quad(n\ge2).
```

Thus $W_1(n)=O_{b,\varepsilon}(n^{2/3+\varepsilon})$ has effective constants and value-error cutoffs for every $\varepsilon>0$. The note gives the announced threshold, a global Diophantine constant, and all-deck poker constants. The supplied Roth file is statement-only (`sorry`); the general algebraic application is conditional on that external input. Quadratic bets already have an unconditional effective endpoint $O(n^{2/3})$ from an elementary polynomial estimate. The endpoint for higher degree does not follow from this addition.

The [unconditional degree bound](research/diophantine-extensions/balanced_algebraic_bounds.md) gives explicit constants for the exponent $2(d-1)/(2d-1)$ in degree $d\ge2$. It includes two exactly checked value-error cutoffs.

## Further theory

The [Diophantine extensions](research/diophantine-extensions/README.md) sharpen this picture. For every irrational bet and every $\eta\ge0$,

```math
W_1(n)=O\!\left(n^{2/3}(\log n)^\eta\right)
\iff q_{k+1}=O\!\left(q_k(\log q_k)^{3\eta/2}\right).
```

For almost every positive bet, this bound holds exactly when $\eta>2/3$; the endpoint bound fails. The exact Hausdorff dimension of the bet set with power growth exponent $\gamma\in[2/3,1)$ is $4(1-\gamma)/(2-\gamma)$.

For **almost every positive bet**, the [logarithmically weighted distribution](research/diophantine-extensions/haar_logarithmic_law.md) of the normalized loss converges. Its limit is obtained by drawing a Haar-random unimodular lattice, translating it uniformly modulo that lattice, and minimizing the bet's cost. The proof also covers subsequences with any probability limit of the lattice occupation measures.

Logarithmic averaging has a complete occupation-measure criterion for bounded-type bets. An explicit continued fraction with alternating, rapidly lengthening blocks of 1s and 2s proves that bounded partial quotients alone do not guarantee a logarithmic distribution.

Further results include an [exact three-player threshold-equilibrium density](research/three-player/README.md), the [leading Newman correction](research/newman/newman_leading_constant.md)

```math
V_\infty-V(n,\infty)
\sim\frac{(\sqrt2-1)\zeta(3/2)}{\pi}
\sqrt{\frac3{4\pi^2-36}}\,n^{-3/2},
```

and [negative-FGM transition theorems](research/dependent-hands/negative_fgm_transition.md): a transition exists for every positive bet, and exact algebraic certificates prove uniqueness for bets 1 and 2. Uniqueness for every bet remains open.

## Other results and research

| Topic | Contents | Status |
|---|---|---|
| [Diophantine extensions](research/diophantine-extensions/README.md) | Sharp logarithmic growth, almost-everywhere endpoint behavior, Hausdorff spectrum, Haar logarithmic law, and a bounded-type counterexample | Analytic proofs; the almost-everywhere unbounded-type logarithmic distribution remains open |
| [Effective algebraic bets](research/diophantine-extensions/effective_algebraic_bets.md) | Explicit Diophantine-to-poker constants, algebraic-bet power bounds, and finite-deck value-error cutoffs | Transfer proved; general algebraic effectivity assumes the announced effective Roth statement; quadratic endpoint unconditional |
| [Quadratic bets](research/quadratic-bets/README.md) | Periodic phase laws, logarithmic distribution, exact common-tail endpoint, an exact $\sqrt2$ overlap certificate, and a preserved 40-million-deck numerical illustration | Proof notes and exact certificate; floating-point illustration separately identified |
| [Finite Newman poker](research/newman/README.md) | Four-candidate exact value, correction sign/zeros/reflection, exact saturation, the explicit $n^{-3/2}$ leading constant, and complete pure-optimal Player 2 classification for integer caps $b\ge2$ | Analytic proofs and reproducible exact arithmetic checks |
| [Three-player poker](research/three-player/README.md) | Natural density of the equal-caller-threshold family for bets 1–4 and all positive bets outside a countable exceptional set | Analytic proof and exact degree-eight irreducibility certificates; unrestricted pure equilibrium forms remain open |
| [Dependent hands](research/dependent-hands/README.md) | Positive-FGM sign, negative-FGM transition existence and window, unique transitions for bets 1 and 2, polynomial copulas and sparse LP | FGM proofs and exact resultant/Sturm certificates; general transition uniqueness and richer continuum phases remain open |
| [Raises](research/raises/README.md) | Unrestricted pure-equilibrium MILP, exact positive-witness verification, two canonicalization lemmas, portable models, and retained experiments | Finite positive certificates; no general pure-existence classification |
| [Research history](research/history/README.md) | Earlier distribution proof and research overviews | Historical snapshots with supersession notices |

## Quick verification

Python 3.10 or newer, with its standard library, runs the core exact certificates:

```bash
make check
```

The three-player and negative-FGM algebraic certificates additionally use the pinned SymPy dependency:

```bash
python3 -m pip install -r requirements-theory.txt
make check-theory
```

To compile the paper with Tectonic:

```bash
make paper
```

NumPy and SciPy are required only for the optimization tools; Matplotlib is used for the figure. Gurobi is an optional licensed backend. See [reproduction](docs/reproduction.md) for numerical smoke checks, solver commands, and evidence limits.

## Proof and evidence policy

The distribution, growth, logarithmic-law, and Newman leading-constant results are analytic. Exact certificates support the three-player algebraic independence and the two negative-FGM uniqueness cases. The other Newman notes provide proofs with exact arithmetic checks, and the quadratic example has an exact field-arithmetic certificate. A finite numerical sweep is supporting evidence; floating-point solver infeasibility is not an exact impossibility certificate. Historical pilot aggregates are labeled when raw profiles were not retained.

These are research manuscripts with recorded audits, not proof-assistant formalizations or a claim of publication priority throughout the literature. The independent source paper is referenced rather than redistributed. Original material in this repository is released under the [MIT license](LICENSE).
