# The unique mixed equilibrium at a zero-correlation polynomial copula

**Research draft, 9 December 2026.** Set $b=2$ and let the two ranks have density $h(x,y)=1+ef(x)f(y)$ with $f(x)=6x^2-6x+1$ and $e=4/5$. Both marginals are uniform and the correlation is zero. Both players must randomize on the same interval, of length greater than $0.2685$. The equilibrium below is unique up to null sets. The proof combines explicit indifference equations, a three-dimensional existence certificate, and exact inequalities against all measurable deviations. [Original numerical benchmark](dependent_hands_research_notes.md) · [Independent continuum value certificate](polynomial-value.md)

Write $F(x)=x(1-x)(1-2x)$, $I(x)=(1+ef(x)^2)^{-1/2}$, $G(x)=f(x)I(x)$. Then $F'=f$, $G'=f'I^3$, and $I'=-efG'$. Three thresholds $l,m,k$ have the following enclosures: each displayed center is within $1.01\cdot10^{-12}$ of the true threshold.

| $l$ | $m$ | $k$ |
|---:|---:|---:|
| 0.10034064972369 | 0.36891874225107 | 0.79278322883199 |

Set $d=1-m$, and define

```math
c=-\frac{e[2F(l)+F(k)]}{I(m)+2I(l)},\qquad
t=\frac{e[F(l)+8F(m)]}{3[2I(m)+I(l)]}.
```

The bettor opens with probability one below $l$ and above $k$, and zero between $m$ and $k$. The caller folds below $l$ and between $m$ and $d$, and calls above $d$. On $l<x<m$ their respective probabilities are

```math
\beta(x)=cG'(x),\qquad \gamma(x)=1/3+tG'(x).
```

The exact value is the integral in §3, with the certified bounds $0.0868758908574<V<0.0868758909100$ chips per hand.

## 1. Equilibrium equations

Write $C=\int\gamma$, $J=\int f\gamma$, $B=\int\beta$ and $H=\int f\beta$ over $[0,1]$. Subscripts $x$ on these letters mean the integral only up to $x$. The displayed strategies have moments

```math
\begin{aligned}
C&=(m-l)/3+m+t[G(m)-G(l)],&
J&=[4F(m)-F(l)]/3-t[I(m)-I(l)]/e,\\
B&=l+1-k+c[G(m)-G(l)],&
H&=F(l)-F(k)-c[I(m)-I(l)]/e .
\end{aligned}
```

The betting gain $D$ and the change $Z$ in Player 1's payoff when the caller calls instead of folding are

```math
D=2[1-x-ef(x)F(x)]+6[C_x+ef(x)J_x]-4[C+ef(x)J],
\qquad Z=2[B+ef(x)H]-6[B_x+ef(x)H_x].
```

On the proposed common interval, substituting the moments and $I',G'$ makes each expression affine in $f(x)$. Equating the two coefficients of $f$ to zero gives the formulas for $c,t$ above. The two constant terms vanish precisely when the first two of these equations hold; the third imposes $D(k)=0$:

```math
\begin{aligned}
E_1 &=1-k-2l+c[G(m)+2G(l)]=0,\\
E_2 &=2-2l-4C-6tG(l)=0,\\
E_3 &=2C+4(k-1)+ef(k)[2J+4F(k)]=0.
\end{aligned}
```

In particular at a root $D=Z=0$ throughout $[l,m]$. In the gap $m<y<k$ the bettor has no further bets, so $Z(y)=6cI(m)[f(y)-f(m)]$. This changes sign at $d=1-m$.

## 2. Certifying existence and all best responses

The [standard-library checker](verify_polynomial_equilibrium.py) computes a cube centered within $2^{-64}$ of the tabulated point and with radii at most $10^{-12}+2\cdot2^{-64}$. It applies the invertible preconditioner

```math
M=10^{-3}\begin{pmatrix}
-465&-83&-144\\22&-187&7\\-62&164&290
\end{pmatrix}.
```

The determinant of the integer matrix is $27466316$. On both faces normal to coordinate $i$, partition each free side into 32 subintervals and use interval arithmetic to evaluate $(ME)_i$. Its sign is strictly negative on the lower face and strictly positive on the upper face. The Poincaré–Miranda theorem therefore gives a zero of $ME$, hence of $E$, inside the cube. All products, divisions and square roots use outward rounding to dyadics with denominator $2^{64}$, including the rational constants.

For every such zero the checker establishes $0<\beta,\gamma<1$ on $[l,m]$ and the following strict signs on the open subintervals, using the true continuum gains.

| Interval | Betting gain $D$ | Calling change $Z$ |
|---|---:|---:|
| $(0,l)$ | positive | positive |
| $(l,m)$ | zero | zero |
| $(m,d)$ | negative | positive |
| $(d,k)$ | negative | negative |
| $(k,1)$ | positive | negative |

On $(m,k)$ the signs of $Z$ follow from the factorization above and $c<0$, as certified by the formula and its bounds. Outside $[l,m]$ the gains reduce to polynomials in the rank with interval-enclosed coefficients. The checker encloses these polynomials on 1,024 subintervals of each required range. Near an endpoint known to be a zero, it encloses the derivative with a strict sign all the way from that endpoint. The formulas in the checker follow by substituting the prefix moments for each pure region in $D,Z$. These signs and the indifference interval prove that the indicated strategies are best replies to each other.

## 3. Value and uniqueness

Always checking has value zero. Against the equilibrium calls, the optimal additional gain is the integral of $D$ over $[0,l]$ and $[k,1]$. Antiderivatives there are respectively

```math
L(x)=2x-x^2-eF(x)^2-4Cx-4eJF(x),\qquad
U(x)=2Cx+2x^2-4x+e[2JF(x)+2F(x)^2].
```

Thus $V=L(l)+U(1)-U(k)$. The same interval certificate encloses this expression, yielding the stated numerical bounds.

Every optimal betting strategy is a best reply to the displayed calling strategy, so it has the displayed probabilities outside the common interval by the strict signs. Conversely the displayed caller is a best reply to any optimal betting strategy. Its interior mixing forces $Z=0$ almost everywhere on $(l,m)$, hence everywhere there by continuity. Writing $Y=2H-6H_x$, differentiation of this identity gives $6\beta(1+ef^2)=ef'Y$ almost everywhere. Since $Y'=-6f\beta$, one obtains $Y'=-eff'Y/(1+ef^2)$ and hence $Y$ is a constant times $I$. This forces $\beta=c'G'$ for some $c'$. The coefficient of $f$ in §1 now fixes $c'=c$, since $I(m)+2I(l)>0$.

For any optimal calling strategy the strict signs of $Z$ fix its exterior actions, and mixing of the displayed bettor forces $D=0$ in the interior. With $Y=-2F+6J_x-4J$, the derivative equation is $6(\gamma-1/3)(1+ef^2)=-ef'Y$, and $Y'=6f(\gamma-1/3)$. It follows again that $Y$ is proportional to $I$, and $\gamma=1/3+t'G'$ is forced. The coefficient of $f$ fixes $t'=t$ because $2I(m)+I(l)>0$. These differentiations are valid almost everywhere for arbitrary measurable profiles because their prefix moments are absolutely continuous. This proves uniqueness and necessary mixing. In particular the three cut points are uniquely characterized by their certified cube and the equations, since every root there yields the same equilibrium and the strict inequalities determine its cut points.

Run `python3 research/dependent-hands/verify_polynomial_equilibrium.py` to reproduce the root, all phase signs, and the value enclosure. The full phase diagram as both copula coefficients vary remains open.
