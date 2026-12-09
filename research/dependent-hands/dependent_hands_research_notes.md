# Dependent-hand poker: a concrete optimization research direction

These notes concern extensions of Kulhia and Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker* (2026), especially Theorems 40–41. The mathematical observations below are derived here; no literature-priority claim is made. The numerical results are exploratory computations; see the repository provenance record for execution history.

## A two-parameter family with fixed ordinary correlation

Set

```math
p_1(x)=1-2x,\qquad p_2(x)=6x^2-6x+1,
```

and consider

```math
h_{\theta,\eta}(x,y)=1+\theta p_1(x)p_1(y)+\eta p_2(x)p_2(y),
\qquad 0\le x,y\le1.
```

Both polynomials have zero integral and absolute value at most one. Thus
$|\theta|+|\eta|\le1$ is a sufficient positivity condition, and strict inequality gives a density bounded away from zero. Both marginal distributions are uniform.

Orthogonality gives

```math
\mathrm{Cov}(X,Y)=\frac{\theta}{36},\qquad
\mathrm{Corr}(X,Y)=\frac{\theta}{3},
```

independently of $\eta$. Varying $\eta$ therefore changes the dependence structure while preserving Pearson correlation. The line $\eta=0$ is the paper's FGM family. The [reverse likelihood-ratio result](reverse-likelihood.md) certifies a region with pure optimal strategies for every bet. The full classification of equilibrium intervals in this larger family remains open.

## A sparse LP using prefix moments

Divide the unit interval into $N$ equal cells, indexed by $i=0,\ldots,N-1$. Let $f_{ki}$ be the cell average of basis function $f_k$, with $f_0=1$, $\lambda_0=1$. The exact cell probability is

```math
q_{ij}=\frac1{N^2}\sum_{k=0}^r\lambda_k f_{ki}f_{kj}.
```

For the proposed family, $(f_1,f_2)=(p_1,p_2)$ and $(\lambda_1,\lambda_2)=(\theta,\eta)$. Polynomial antiderivatives compute the cell averages exactly for rational parameters and grid endpoints.

Let $\gamma_i\in[0,1]$ be the second player's calling probability. Introduce

```math
P_{k,i}=\frac1N\sum_{j< i}f_{kj}\gamma_j,\qquad S_k=P_{k,N},
```

with sparse recurrences

```math
P_{k,0}=0,\qquad P_{k,i+1}=P_{k,i}+\frac{f_{ki}}N\gamma_i.
```

The first player's conditional gain from betting rather than checking at cell $i$ is

```math
\Delta_i=a_i+\sum_{k=0}^r\lambda_k f_{ki}
\left(2(b+1)P_{k,i}-(b+2)S_k+\frac{b+1}{N}f_{ki}\gamma_i\right),
```

where the precomputed constant is

```math
a_i=\sum_{k=0}^r\lambda_k f_{ki}
\left(\frac{f_{ki}}N+\frac2N\sum_{j>i}f_{kj}\right).
```

The minimax LP minimizes $N^{-1}\sum_i t_i$, subject to
$t_i\ge0$, $t_i\ge\Delta_i$, the probability bounds, and the prefix recurrences. Symmetry makes the always-check expected payoff zero. In this symmetric family, the discrete model with zero tie payoff also gives exactly the payoff of continuum strategies that are constant on these cells: the antisymmetric showdown term integrates to zero within each diagonal cell.

The formulation uses $(r+3)N+(r+1)$ variables and $O(rN)$ nonzero coefficients. It avoids materializing a dense $N\times N$ payoff matrix. This is a formulation improvement before any hardware upgrade. The prototype uses floating-point coefficients and HiGHS through SciPy; it does not yet produce exact certificates.

## Exploratory results already obtained

For $b=2,\theta=0,\eta=0.8$:

| Cells | Finite LP value |
|---:|---:|
| 80 | 0.0868196685356803 |
| 160 | 0.0868739515035073 |
| 320 | 0.0868742001305921 |
| 640 | 0.0868750326439288 |
| 1280 | 0.0868757802578940 |
| 2560 | 0.0868758275860887 |

An independently implemented dense formulation agrees at $N=80,160,320$ to approximately $10^{-15}$. At $N=1280$, the sparse model has 6,403 variables and 21,760 stored nonzeros, including explicitly stored zero coefficients. The observed solve times here were about 0.18 seconds at $N=1280$ and 0.55 seconds at $N=2560$.

Roughly one quarter of the returned betting and calling probabilities are strictly between zero and one under a $10^{-6}$ classification tolerance. This persists under refinement, suggesting a continuum mixing interval even though correlation is zero. **This is not a proof:** finite LP solutions can be nonunique, floating-point tolerances affect the reported mixing fraction, and grid mixing does not establish the absence of pure continuum equilibria. The displayed values are numerical approximations. A [later continuum certificate](polynomial-value.md) uses a rounded pair of 640-cell profiles to bound the value and proves that every optimal calling rule is nonmonotone. The [benchmark equilibrium](polynomial-equilibrium.md) proves necessary mixing and gives both exact profiles.

## Route to an exact or validated result

For polynomial kernels and piecewise-constant rational candidate strategies, continuum best-response gain functions are piecewise polynomials. If the basis has maximum degree $d$, these gains have degree at most $2d+1$; here at most five.

1. Rationalize the computed candidate probabilities.
2. Construct the true continuum gain functions, including behavior inside each cell.
3. Isolate their roots using exact polynomial arithmetic or validated interval methods.
4. Integrate their positive or negative parts to obtain rigorous best-response upper and lower bounds on the value.
5. Refine the cells responsible for the largest residual exploitation.

This certifies performance against all measurable continuum deviations, rather than only against grid strategies. A phase theorem requires additional work: use the LP to suggest interval patterns, solve their indifference equations, verify all best-response signs, and prove uniqueness or exclude other equilibrium shapes.

A useful local analytic observation is available for a rank-one kernel $1+\eta f(x)f(y)$. On a common interval where both players are indifferent, differentiating their cumulative-moment equations yields profiles

```math
\beta(x)=\frac{\eta A f'(x)}{2(b+1)(1+\eta f(x)^2)^{3/2}},\qquad
\gamma(x)=\frac1{b+1}-\frac{\eta B f'(x)}{2(b+1)(1+\eta f(x)^2)^{3/2}},
```

for constants $A,B$. Endpoint conditions and the outside strategy regions determine these constants. This generalizes the shape of the FGM mixing formulas, but is only a local indifference identity. It does not prove that the candidate probabilities lie in $[0,1]$, that endpoints exist, or that the strategy is globally optimal. Several basis functions lead to a low-dimensional linear ODE for the cumulative moments.

## Why correlation sign alone is insufficient

A direct construction from the paper's positive-FGM theorem gives uniform marginal distributions with correlation $-77/96$ for which neither player has a pure optimal strategy.

Partition the unit interval into $L=[0,1/4]$, $M=[1/4,3/4]$, $H=[3/4,1]$. Put probability $1/4$ on each of $L\times H$ and $H\times L$, using independent uniform coordinates within those rectangles. Put probability $1/2$ on $M\times M$, with a rescaled FGM density of positive parameter one. The marginals are uniform, and

```math
\mathrm{Cov}(X,Y)=-\frac9{128}+\frac1{288}=-\frac{77}{1152}.
```

Own interval membership reveals the opponent's interval. Consequently $M\times M$ is a common-knowledge subgame identical, after rescaling, to the paper's positive-FGM game. Both players must randomize there, so a global pure optimum is impossible. This concerns ordinary correlation, not stronger order-theoretic definitions of negative dependence. No novelty claim is made for this construction.

## Prototype

[dependent_hands_sparse_lp.py](dependent_hands_sparse_lp.py) preserves the tested sparse formulation with the bet fixed at two. It requires NumPy and SciPy and prints the refinement sequence above. It is exploratory software, not a certified solver or a completed continuum classification.
