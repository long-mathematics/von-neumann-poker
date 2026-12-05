# Dependent hands

## Proved positive-FGM sign result

The [FGM sign proof](fgm_positive_sign_proof.md) resolves the sign of the parameter $\mu$ in the source's Theorem 41 for every $b>0$ and $0<\theta\le1$. It proves the stronger endpoint inequality $b(1-m_2)>(b+2)m_1$ and the resulting shape of the middle-interval calling probability.

## Polynomial-copula extension

The [research notes](dependent_hands_research_notes.md) introduce a two-parameter density with uniform marginals, compute its correlation, derive a sparse prefix-moment LP, and give a counterexample to a classification based only on negative correlation. Exact density and payoff calculations are distinguished from exploratory grid calculations.

The numerical script fixes bet $b=2$ and currently runs the example $\theta=0$, $\eta=0.8$ on several grids:

```bash
python3 -m pip install -r requirements.txt
python3 research/dependent-hands/dependent_hands_sparse_lp.py
```

Grid values and mixing fractions are floating-point evidence, not certified continuum phase statements. The negative-FGM transition uniqueness question and the broader polynomial-copula phase classification remain open. See [open problems](../../docs/open-problems.md).
