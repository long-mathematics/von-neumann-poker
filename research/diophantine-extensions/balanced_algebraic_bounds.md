# An all-deck bound without a Roth hypothesis

**Research note, 8 December 2026.** For a positive algebraic irrational bet of degree $d$, an elementary polynomial estimate gives an explicit constant for the exponent $2(d-1)/(2d-1)$. The calculation below also improves the dependence on a supplied Diophantine constant. Use the distinct-card game with one fixed bet and no raises, and the notation of the [effective transfer](effective_algebraic_bets.md).

## Balancing the convergent bound

Suppose that $b>0$ is irrational, $\alpha=b/(b+2)$ and $\Vert q\alpha\Vert\ge K^{-1}q^{-1-\eta}$ for every integer $q\ge1$, with $K\ge1$ and $\eta\ge0$. Write $D=(b+1)(b+4)$, $\kappa=D/(b+2)$, and

```math
A_b=\max\left\{\frac bD\left(\kappa+\frac{b+3}2\right)^2,
\frac{3(b+1)(b+2)^2}D\right\},
\qquad M=\max(4\kappa,2/\alpha).
```

For $r=3+2\eta$ and $\gamma=1-1/r$, the following holds for every $n\ge2$.

```math
0\le W_b(n)=n(n-1)(V(n)-V_1(n))
\le 2 A_b M K^{2/r} n^\gamma .
```

**Small decks and a linear estimate.** In the [finite-game lemma](../../papers/diophantine-distributions/poker_diophantine_distribution.tex) put $c=n-1/2$ and $t_0=c/\kappa$. We first prove $W_b(n)\le2A_b n$ for all decks. Here $A_b\ge3$ since $(b+2)^2\ge b+4$. When $t_0<1$, never betting gives $W_b(n)\le bc^2/D< bc/(b+2)< n$.

Otherwise take $t=\lfloor t_0\rfloor$ and $p=\lceil\alpha t\rceil$. Then $1\le p\le t$, $p+t\le2t_0< n$ since $\kappa>2$, and $-1<\alpha t-p\le0$ is in the admissible strip. We have $|e|=|\kappa(t_0-t)+\alpha t-p|\le\kappa$ and $c+|e|+1\le2n$ because $\kappa\le c$. Using the lemma's upper cost bound with $|\sigma|\le b+2$ gives

```math
W_b(n)\le \frac bD\left(\kappa+\frac{b+2}2\right)^2
+\frac{2(b+1)(b+2)^2}D n
\le A_b+\frac23 A_b n\le 2A_b n.
```

**Choice of scale.** Put $x=(n/K^2)^{1/r}$. If $x< M$ use the linear estimate and $n=xK^{2/r}n^\gamma$. Otherwise take the first convergent denominator $q'$ exceeding $x$, with predecessor $q$. The convergent inequality and the assumed lower bound give

```math
x< q'< Kq^{1+\eta}\le Kx^{1+\eta}.
```

Thus $q'\ge\lceil 2/\alpha\rceil$ and $n/q'>Kx^{2+\eta}\ge4\kappa$. Section 4 of the effective transfer now gives

```math
W_b(n)\le A_b(q'^2+n/q')\le2A_b K^2x^{2+2\eta}
=2A_bK^{2/r}n^\gamma.
```

Combining the cases proves the stated bound. The exponent of $K$ in the constant is $2/r$.

## Degree bound and rational computation

For an irreducible integer polynomial $f$ of degree $d\ge2$ defining $\alpha$, let $H$ be the sum of the absolute coefficients. Section 3 of the [effective note](effective_algebraic_bets.md) gives $\Vert q\alpha\Vert\ge q^{1-d}/(dH)$ for **all** denominators by the mean value theorem alone. Thus take $K=dH$, $\eta=d-2$, $r=2d-1$. This gives the quadratic endpoint and a weaker unconditional exponent in higher degrees. The separate result approaching $2/3$ effectively in every degree still assumes the announced Roth statement.

Given a rational bracket $0< l\le b\le u$, use $\kappa=b+3-2/(b+2)< u+3$ and set

```math
A^+=\frac{\max\{u(3(u+3)/2)^2,\,3(u+1)(u+2)^2\}}{(l+1)(l+4)},
\qquad M^+=\max(4(u+3),2+4/l).
```

Then $C=2A^+M^+\lceil(K^2)^{1/r}\rceil$ is a rational upper bound for the constant. Since $n(n-1)\ge n^2/2$, to ensure $V(n)-V_1(n)\le\delta$ for every $n\ge N$, it suffices to take $N\ge2$ with

```math
N^{2d}\ge(2C/\delta)^{2d-1}.
```

For $g(X)=X^d-2$ the positive root lies between 1 and 2 and irreducibility follows by Eisenstein at 2. Take the primitive part of $(1-T)^dg(2T/(1-T))$ for $f$. With that bracket and $\delta=1/1000$, the [exact checker](../../scripts/check_algebraic_bounds.py) reproduces the following sufficient cutoffs.

| Bet | Primitive coefficients in ascending order | K | C | N |
|---|---|---:|---:|---:|
| Square root of 2 | (−1, 2, 1) | 8 | 2,304 | 99,457 |
| Cube root of 2 | (−1, 3, −3, 5) | 36 | 2,880 | 430,215 |

The checker tests the polynomial substitution and both integer roundings. These are the least cutoffs satisfying the displayed sufficient inequality with the stated constants. Optimal game cutoffs could be smaller.
