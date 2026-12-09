# A zero-correlation copula where optimal calling must be nonmonotone

**Research draft, 9 December 2026.** For the [polynomial hand density](dependent_hands_research_notes.md) with $\theta=0$, $\eta=4/5$ and bet $b=2$, the continuum value satisfies

```math
\frac{55962346352098750070276861}{644245094400000000000000000}
\le V\le
\frac{11200238412098371105688149}{128849018880000000000000000}.
```

In particular $0.08686499<V<0.08692530$. **Every monotone calling rule concedes more than $0.0871$ chips per hand**, including randomized rules with a nondecreasing or nonincreasing calling probability. Thus an optimal caller must be nonmonotone, up to changes on null sets. The same conclusion holds in the open neighborhood $|\theta|+|\eta-4/5|<1/40000$ at bet two. The [equilibrium proof](polynomial-equilibrium.md) determines the unique strategies and shows that both players must mix at the benchmark.

## Bounds against all measurable replies

Write $f(x)=6x^2-6x+1$, $F(x)=2x^3-3x^2+x$ and $e=4/5$. For a profile $p$ define its prefix mass $M_p(x)=\int_0^xp$ and prefix moment $J_p(x)=\int_0^xfp$. Write $T_p(x)=M_p(1)+ef(x)J_p(1)$ and $H_p(x)=M_p(x)+ef(x)J_p(x)$. Symmetry gives zero for the always-check payoff. Opening against a fold improves on showdown by $A(x)=2(1-x-ef(x)F(x))$. A calling strategy $\gamma$ gives Player 1 the cardwise opening gain $D=A+6H_\gamma-4T_\gamma$. A betting strategy $\beta$ gives the change in Player 1's payoff from Player 2 calling at rank $y$ as $Z(y)=2T_\beta(y)-6H_\beta(y)$. Integrating the terminal payoffs gives the continuum bounds

```math
\int_0^1[\beta A+\min(0,Z)]\,dx\ \le V\le\ \int_0^1\max(0,D)\,dx .
```

The [rational profiles](polynomial_profile.json) have 640 equal-width cells. Each run in the file is a length and a probability numerator over the common denominator $10^9$. The [sparse LP](dependent_hands_sparse_lp.py) at 640 cells supplied the candidate probabilities, rounded to the nearest billionth and clipped to $[0,1]$. The bounds require only the retained integers. On each cell the three integrands before clipping, $\beta A,Z,D$, are polynomials of degree at most five. The [checker](verify_polynomial_value.py) recovers their Bernstein coefficients by exact interpolation at six points including the endpoints, using the side of the current cell for $\beta A$. The Bernstein basis functions are nonnegative, sum to one and each integrates to one sixth of the cell width. Thus the mean of the positive parts of the coefficients bounds the mean of $\max(0,D)$ above. Likewise the mean of the negative parts (with their signs) bounds $\min(0,Z)$ below. Summing gives the rational endpoints above.

## Excluding monotone calls

Against any upper calling threshold $d$, use the single pure betting set

```math
[0,102/1000]\ \cup\ [170/1000,179/1000]\ \cup\ [792/1000,1].
```

Against any lower calling threshold, bet on $[1/2,1]$. For the first family the payoff of a betting set $S$ is

```math
W_S(d)=\int_S\left[A(x)-4(1-d-ef(x)F(d))
 +6\mathbf1_{x>d}\big(x-d+ef(x)(F(x)-F(d))\big)\right]dx .
```

For lower thresholds, affineness in the calling profile gives $W_S(0)+W_S(1)-W_S(d)$. Both are polynomials of degree at most six in $d$ between consecutive endpoints of $S$. The checker integrates the displayed expression exactly on each betting interval, interpolates the degree-six Bernstein coefficients on each interval in $d$, and bisects until every coefficient strictly exceeds $871/10000$. Both sets pass on the full interval $0\le d\le1$.

Every nondecreasing calling probability is, up to null sets, a mixture of upper threshold calls: for a uniform $u\in[0,1]$ call where $\gamma(y)>u$. The nonincreasing case similarly gives lower threshold calls. Each of the two witnesses works for its entire family, so the strict bound survives integration over $u$.

Finally, changing the two copula coefficients by total absolute amount $\epsilon$ changes the density pointwise by at most $\epsilon$, since both basis functions have absolute value at most one. At bet two the terminal payoff has absolute value at most three. Every profile's payoff, and hence the unrestricted value, changes by at most $3\epsilon$. The difference between the monotone lower bound and the unrestricted upper bound exceeds $0.0871-0.086926>6/40000$. All densities in the stated neighborhood are strictly positive. This proves the open-region assertion.

Run `python3 research/dependent-hands/verify_polynomial_value.py` for the rational certificates. The verification uses the Python standard library.
