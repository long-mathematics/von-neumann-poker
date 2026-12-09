# Dependent hands

The Farlie–Gumbel–Morgenstern (FGM) model has density $1+\theta(1-2x)(1-2y)$ on the unit square and a fixed positive opening bet. The source is Kulhia and Kuikanmäki, [Theorems 40–41](https://zenodo.org/records/24840890).

## Proved positive-FGM sign result

The [FGM sign proof](fgm_positive_sign_proof.md) resolves the sign of the parameter $\mu$ in the source's Theorem 41 for every $b>0$ and $0<\theta\le1$. It proves the stronger endpoint inequality $b(1-m_2)>(b+2)m_1$ and the resulting shape of the middle-interval calling probability.

## Negative-FGM transitions

The [negative-dependence theorem](negative_fgm_transition.md) proves that a lowest-hand betting transition exists for every $b>0$. Writing $q=-\theta$, every critical parameter satisfies

```math
\sqrt2-1< q<1.
```

The [all-bet critical-curve theorem](fgm-critical-curve.md) proves that the transition is unique, real analytic and strictly decreasing from 1 to $\sqrt2-1$ as the bet runs from zero to infinity. Its [certificate](verify_fgm_all_bets.py) uses SymPy and PARI/GP.

The lowest hands bet throughout $0< q\le\sqrt2-1$ and check at $q=1$. For $b=1$ and $b=2$, exact resultant and Sturm certificates prove that the critical parameter is unique:

| Bet $b$ | Unique $q_c(b)$, informational decimal |
|---:|---:|
| 1 | 0.669003112286528044… |
| 2 | 0.583941121752823257… |

The [critical polynomial](fgm_critical_polynomial.txt), [rational certificate](fgm_b1_b2_sturm_certificate.json), and [checker](verify_fgm_b1_b2.py) are retained together. From the repository root:

```bash
python3 -m pip install -r requirements-theory.txt
python3 research/dependent-hands/verify_fgm_b1_b2.py
```

These symbolic checks also run under `make check-theory`. They reconstruct the polynomial elimination and verify the exact root counts and enclosures; the analytic proof establishes existence and controls which roots can represent an equilibrium transition.

## Uniform random shares

The [random-share theorem](random-share-equilibrium.md) gives the exact thresholds and value in radicals for all $N\ge3$ and positive bets below the zero-value threshold. It recovers source Theorem 39 for three shares and solves the question in §23.3 for four or more.

## Polynomial-copula extension

The [research notes](dependent_hands_research_notes.md) introduce a two-parameter density with uniform marginals, compute its correlation, derive a sparse prefix-moment LP, and give a counterexample to a classification based only on negative correlation. Exact density and payoff calculations are distinguished from exploratory grid calculations.

The numerical script fixes bet $b=2$ and currently runs the example $\theta=0$, $\eta=0.8$ on several grids:

```bash
python3 -m pip install -r requirements.txt
python3 research/dependent-hands/dependent_hands_sparse_lp.py
```

The [reverse likelihood-ratio criterion](reverse-likelihood.md) proves existence of pure equilibria for continuous positive RR2 densities. It certifies a region of the polynomial family with both parameters nonzero. For the zero-correlation example, the [continuum certificate](polynomial-value.md) bounds the value by $0.08686499<V<0.08692530$ and rules out every monotone calling profile. The [benchmark equilibrium](polynomial-equilibrium.md) identifies the unique strategies, proves that both players mix on the same interval of length greater than 0.2685, and narrows the value to $0.0868758908574<V<0.0868758909100$. The full phase diagram remains open. See the [current research questions](../../docs/open-problems.md).
