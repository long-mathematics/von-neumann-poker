# von Neumann poker

Research by **Christopher D. Long** on finite von Neumann poker, Diophantine approximation, deterministic strategies, dependent hands, and games with raises.

The starting point is Jaakko Kulhia and Jari Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker* (4 December 2026), [Zenodo record 24840890](https://zenodo.org/records/24840890). Source theorems are attributed separately from the deductions developed here. The repository contains analytic proofs, exact finite certificates, numerical illustrations, and explicitly identified open questions.

## Start here

- **Main paper:** [Diophantine growth and empirical distributions of pure-strategy loss in finite poker](papers/diophantine-distributions/poker_diophantine_distribution.pdf) · [standalone LaTeX](papers/diophantine-distributions/poker_diophantine_distribution.tex).
- **All results and their status:** [results catalogue](docs/results.md).
- **Reproduction:** [build and verification commands](docs/reproduction.md).
- **Remaining questions:** [open problems](docs/open-problems.md).
- **Attribution and history:** [sources and provenance](docs/provenance.md).

## Distribution and exact growth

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

## Other results and research

| Topic | Contents | Status |
|---|---|---|
| [Quadratic bets](research/quadratic-bets/README.md) | Periodic phase laws, logarithmic distribution, exact common-tail endpoint, an exact $\sqrt2$ overlap certificate, and a preserved 40-million-deck numerical illustration | Proof notes and exact certificate; floating-point illustration separately identified |
| [Finite Newman poker](research/newman/README.md) | Four-candidate exact value formula, correction sign/zeros/reflection, exact bet saturation, $\Theta(n^{-3/2})$ approach to the unlimited-cap limit, and complete pure-optimal Player 2 classification for integer caps $b\ge2$ | Proof notes and reproducible exact arithmetic checks |
| [Dependent hands](research/dependent-hands/README.md) | Positive-FGM sign theorem, a polynomial-copula extension, sparse LP, and phase investigations | FGM sign proof complete; broader continuum questions remain open |
| [Raises](research/raises/README.md) | Unrestricted pure-equilibrium MILP, exact positive-witness verification, two canonicalization lemmas, portable models, and retained experiments | Finite positive certificates; no general pure-existence classification |
| [Research history](research/history/README.md) | Earlier distribution proof and research overviews | Historical snapshots with supersession notices |

## Quick verification

Python 3.10 or newer is sufficient for all exact certificate checks:

```bash
make check
```

To compile the paper with Tectonic:

```bash
make paper
```

NumPy and SciPy are required only for the optimization tools; Matplotlib is used for the figure. Gurobi is an optional licensed backend. See [reproduction](docs/reproduction.md) for numerical smoke checks, solver commands, and evidence limits.

## Proof and evidence policy

The distribution and growth results are analytic. The Newman notes provide proofs with exact arithmetic checks, and the quadratic example has an exact field-arithmetic certificate. A finite numerical sweep is supporting evidence; floating-point solver infeasibility is not an exact impossibility certificate. Historical pilot aggregates are labeled when raw profiles were not retained.

These are research manuscripts with recorded audits, not proof-assistant formalizations or a claim of publication priority throughout the literature. The independent source paper is referenced rather than redistributed. Original material in this repository is released under the [MIT license](LICENSE).
