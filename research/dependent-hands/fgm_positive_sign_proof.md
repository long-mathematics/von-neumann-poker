# Resolution of the positive-FGM sign question

This note proves the sign question explicitly left open in §23.3 of Kulhia and Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker*. It uses only the equilibrium formulas already established in Theorem 41.

## Theorem

For every bet $b>0$ and every positive FGM parameter $0<\theta\le1$, the parameter $\mu$ in Theorem 41 is strictly negative. In fact the equilibrium endpoints satisfy the stronger inequality

```math
b(1-m_2)>(b+2)m_1.
```

Consequently $m_1+m_2<1$, and throughout the middle interval the second player's calling probability exceeds $1/(b+1)$ and has its unique maximum at $x=1/2$.

## Proof

Write $a=m_1$, $h=1-m_2$, so $0< a,h<1/2$, and let

```math
R(t)=\sqrt{1+\theta(1-2t)^2},\qquad f(t)=\frac{\lambda}{b+1}R(t)^{-3}.
```

The formula for $\lambda$ in Theorem 41 is positive. Since $g_i\le1/4$ and $1\le R_i\le\sqrt2$, it also gives

```math
0<\frac{\lambda}{b+1}\le\frac{\theta}{\sqrt2}<1.
```

Thus $0< f(t)<1$ for every $t\in[0,1]$, and $f(1-t)=f(t)$.

Define

```math
H(t)=t+\int_t^{1/2}f(x)\,dx,\qquad 0\le t\le\frac12.
```

Then $H'(t)=1-f(t)>0$, so $H$ is strictly increasing. The first equation in (8) is exactly

```math
bH(h)=(b+2)H(a).\tag{1}
```

Indeed, $\int_t^{1/2}R(x)^{-3}dx=(1-2t)/(2R(t))$, and $R(1-h)=R(h)$. Alternatively, (1) expresses the second player's indifference at hand $1/2$: the FGM conditional density there is uniform, while the total betting masses below and above $1/2$ are $H(a)$ and $H(h)$.

Since $H(a)>0$ and $(b+2)/b>1$, equation (1) implies $H(h)>H(a)$ and hence $h>a$. Moreover,

```math
b(h-a)=2H(a)+b\int_a^h f(x)\,dx>2a,
```

which proves the asserted stronger endpoint inequality.

The function $g(t)=t(1-t)$ is strictly increasing on $(0,1/2)$, so

```math
g_1=g(a)< g(h)=g_2.
```

The formula for $\mu$ now gives

```math
\mu=\frac{2\theta\bigl(bg_1-(b+2)g_2\bigr)}{b/R_1+(b+2)/R_2}<0,
```

because its denominator is positive and its numerator is less than $-4\theta g_2<0$.

Finally, on the middle interval the caller uses

```math
\gamma(x)=\frac{1-\mu R(x)^{-3}}{b+1}>\frac1{b+1}.
```

For $\theta>0$, $R(x)^{-3}$ has its unique maximum at $x=1/2$, so the same is true of $\gamma$. This concludes the proof. $\square$

## Scope and novelty

The inequality is proved for the complete admissible positive-parameter range $0<\theta\le1$ and every real bet $b>0$. It resolves an explicit question in this version of the paper. This note makes no claim that the statement is unpublished elsewhere; a literature and author check would be needed for that separate claim.

The strict endpoint inequality becomes equality in the independent limit $\theta\to0$, consistently with the classical von Neumann solution.
