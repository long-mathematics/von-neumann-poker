# Negative-FGM transitions: existence, a universal window, and two exact critical parameters

Christopher D. Long — 5 December 2026.

This note develops the negative-dependence transition question in Jaakko Kulhia and Jari Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker* (2026), [Theorem 40 and §23.3](https://zenodo.org/records/24840890). The source proves the equilibrium characterization and monotonicity in the calling threshold; the arguments below prove existence of a transition for every positive bet, a universal parameter window, and uniqueness for bets $b=1,2$.

The source dependencies are Theorem 40, pp. 52–53, its proof on pp. 56–58, and the open question on p. 110. The analytic arguments and exact algebraic certificates are distinguished from the informational decimal evaluations below.

## Statement and model

The two continuous hands have density

```math
h(x,y)=1-q(1-2x)(1-2y),\qquad
(x,y)\in[0,1]^2,\qquad 0< q\le1.
```

Thus the source's dependence parameter is $\theta=-q$. The opening bet is $b>0$, and there are no raises. Theorem 40 gives a unique equilibrium in pure strategies: the caller uses one threshold, and the first player bets on an interval of low hands and an interval of high hands. Under sufficiently strong negative dependence, the low betting interval can exclude the lowest hands.

**Theorem.** For every $b>0$, the equilibrium's lowest hands bet for $0< q\le\sqrt2-1$ and check at $q=1$. At least one transition occurs, and every critical parameter satisfies

```math
\boxed{\sqrt2-1< q<1.}
```

For $b=1$ and $b=2$, there is exactly one critical parameter $q_c(b)$. The lowest hands bet for $q\le q_c(b)$ and check for $q>q_c(b)$, with the equality case interpreted as in Theorem 40(d).

| Bet $b$ | $q_c(b)$, informational decimal | $\theta_c(b)=-q_c(b)$ |
|---:|---:|---:|
| 1 | 0.669003112286528044… | −0.669003112286528044… |
| 2 | 0.583941121752823257… | −0.583941121752823257… |

The parameters are specified exactly by the polynomial and isolating intervals in §4. The [all-bet continuation](fgm-critical-curve.md) proves uniqueness and strict decrease for the full range of bets.

## 1. The boundary where the lowest hand is indifferent

Put $\alpha=b/(b+2)\in(0,1)$. For each $q$, let $d\in(0,1)$ be the unique boundary where hand zero is indifferent:

```math
(b+2)(1-d)(1+qd)=2,
\qquad\text{equivalently}\qquad
\alpha=d(1-q+qd).
```

Theorem 40's caller-balance function is strictly decreasing in the calling threshold. Evaluated at this boundary $d$, a positive balance means the equilibrium's lowest hands bet; a negative balance means they check. This uses monotonicity for each fixed $q$ and makes no monotonicity assumption as $q$ varies.

Write $v=qd$, $z=1-\kappa$, and let $a$ be the upper endpoint of the low betting interval at the boundary, setting $a=0$ if that interval is empty. Here $\kappa$ is the lower endpoint of the high betting interval. Then

```math
d=\frac{\alpha+v}{1+v},\qquad
q=\frac{v(1+v)}{\alpha+v},\qquad
w=q(1-2d)=\frac{v(1-2\alpha-v)}{\alpha+v}.
```

For fixed $\alpha$, the parameter $q$ increases strictly with $v$, because the derivative of the displayed expression for $q$ has numerator $\alpha+2\alpha v+v^2>0$. The physical parameter range is $0< v\le\sqrt\alpha$.

At the boundary, the lower betting gain factors as

```math
2x\left[q(1-x)(1-2x)-\frac{1-v}{1+v}\right].
```

Consequently a positive low betting interval exists exactly when

```math
\alpha< f(v):=\frac{v^2(3+v)}{1-v}.
```

The function $f$ is strictly increasing on $(0,1)$, since

```math
f'(v)=\frac{2v(3-v^2)}{(1-v)^2}>0.
```

Before this interval appears, the caller balance is strictly positive, so no critical parameter occurs there. At every critical parameter,

```math
0< a<\frac12,\qquad
0< z<\min\left(\frac12,1-d\right).
```

After division by $b+2$, the caller balance at the boundary is

```math
F(q)=\alpha z\bigl[1+w(1-z)\bigr]
-a\bigl[1-w(1-a)\bigr].
```

Thus the critical parameters are the zeros of this function.

## 2. Three polynomial equations for a critical parameter

Set $V=v(1+v)^2$ and $W=v(1-2\alpha-v)$. A critical parameter satisfies

```math
\mathcal A
=V(1-a)(1-2a)-(1-v)(\alpha+v)=0,
```

```math
\mathcal U
=2z(1+v)\bigl[\alpha-v^2+3v(1+v)z-2v(1+v)z^2\bigr]
-(1-\alpha)(\alpha+v)(1-v+2vz)=0,
```

```math
\mathcal Z
=\alpha z\bigl[\alpha+v+W(1-z)\bigr]
-a\bigl[\alpha+v-W(1-a)\bigr]=0.
```

The first is the lower endpoint equation. For the second, define the source's conditional quantities, in the present sign convention, by

```math
S(x)=2(1-x)\bigl[1+q(1-2x)x\bigr],\qquad
C_d(x)=(1-d)\bigl[1+q(1-2x)d\bigr].
```

The upper betting gain is $b(C_d-S)$, so the upper endpoint solves $S(\kappa)=C_d(\kappa)$, yielding $\mathcal U=0$. The third equation is caller indifference: $\mathcal Z=(\alpha+v)F(q)$.

The quadratic $\mathcal A$ also gives a useful direct elimination. If $C_0=V-(1-v)(\alpha+v)$, then

```math
a^2=\frac32a-\frac{C_0}{2V},
```

and $\mathcal Z=0$ implies

```math
a=
\frac{2V\alpha z(\alpha+v+W-Wz)+WC_0}
{V\bigl[2(\alpha+v)+W\bigr]}.
```

The denominator is strictly positive on the physical region, because

```math
2(\alpha+v)+W=2\alpha(1-v)+v(3-v)>0.
```

These equations give a semialgebraic formulation of the general uniqueness question using a quadratic, a cubic, and a quadratic.

## 3. Existence and a universal window for every bet

At the continuous extension $q=0$, the boundary has $d=\alpha$, the low interval is empty, and $z=(1-\alpha)/2$. Therefore $F(0)=\alpha z>0$.

At $q=1$, we have $d=v=\sqrt\alpha$. The lower equation becomes

```math
a(3-2a)=\frac{2d}{1+d}.
```

The function $a(3-2a)$ increases on $[0,1/2]$. At $a=d/2$, the right side exceeds the left side by

```math
\frac{d(1-d)^2}{2(1+d)}>0.
```

Hence $a>d/2$. Theorem 40 also gives $z<1/2$. The normalized caller balance at $q=1$ is

```math
F(1)=d^2z\bigl[2(1-d)-(1-2d)z\bigr]
-a\bigl[2d+(1-2d)a\bigr].
```

Both endpoint expressions are strictly increasing over their physical endpoint ranges. Substituting the bounds $z<1/2$ and $a>d/2$ therefore gives

```math
F(1)
< d^2\left(\frac34-\frac d2\right)
-d^2\left(\frac54-\frac d2\right)
=-\frac{d^2}{2}<0.
```

The endpoint roots, low-interval length, and balance vary continuously with $q$, including the point where the low interval appears. The opposite endpoint signs establish existence of a critical parameter in $(0,1)$ for every positive bet.

At every critical parameter the low interval is nonempty, which requires

```math
q>\frac{1-v}{1+v}.
```

Since $v=qd< q$, we obtain

```math
q>\frac{1-q}{1+q},\qquad\text{hence}\qquad q>\sqrt2-1.
```

In fact the low interval at the boundary is empty throughout $0< q\le\sqrt2-1$, making $F(q)>0$ there. The lowest hands consequently bet throughout that entire parameter range. The strict negative sign at $q=1$ proves that the lowest hands check there. Every critical parameter lies in the stated open window, equivalently $-1<\theta<1-\sqrt2$.

## 4. Exact uniqueness certificates for bets one and two

Eliminate $a$ and $z$ by

```math
R_1=\mathrm{Res}_a(\mathcal A,\mathcal Z),\qquad
R=\mathrm{Res}_z(R_1,\mathcal U).
```

The exact factorization is

```math
R=16v^7(v+1)^8(\alpha+v)^2P(\alpha,v),
```

where $P$ is an integer polynomial with bidegree $(18,23)$, total degree $31$, and $326$ monomials. The full [critical polynomial](fgm_critical_polynomial.txt) is retained; its machine-readable expression uses `al` for $\alpha$. All prefactors are nonzero in the physical parameter interval, so every critical parameter is a zero of $P$.

For $b=1$, we have $\alpha=1/3$. Every physical critical parameter lies in the guard interval $1/4< v<3/5$: the onset polynomial

```math
v^2(3+v)-\alpha(1-v)
```

equals $-3/64$ at $v=1/4$, while $(3/5)^2-\alpha=2/75>0$. The strict increase of $f$ shows that the low-interval onset occurs after the lower guard endpoint, and $v\le\sqrt\alpha$ places the physical upper endpoint below the upper guard endpoint.

For $b=2$, we have $\alpha=1/2$. The same argument places every physical critical parameter in $3/10< v<3/4$: the onset polynomial equals $-53/1000$ at $v=3/10$, and $(3/4)^2-\alpha=1/16>0$.

Exact rational Sturm sequences for the two specialized polynomials give:

| Bet $b$ | $\alpha$ | Guard interval | Variations at lower endpoint | Variations at upper endpoint | Roots in interval |
|---:|---:|---:|---:|---:|---:|
| 1 | $1/3$ | $(1/4,3/5)$ | 9 | 8 | 1 |
| 2 | $1/2$ | $(3/10,3/4)$ | 9 | 8 | 1 |

Thus each entire guard interval contains exactly one algebraic candidate. The existence proof in §3 supplies a physical zero. It must be that unique candidate, which proves uniqueness and excludes any extraneous elimination root in the relevant interval. The sign of $F$ is positive below this unique zero and negative above it, by continuity and the endpoint signs. Theorem 40(d) gives the equality convention stated in the theorem.

## Exact certificates and reproduction

The [Sturm certificate](fgm_b1_b2_sturm_certificate.json) retains the specialized integer coefficients, guard intervals, sign sequences, variation counts, and rational enclosures of $v$ and $q_c(b)$. The [checker](verify_fgm_b1_b2.py) reconstructs the eliminant from the three equations, verifies its factorization against the retained polynomial, and recomputes the exact certificate arithmetic.

From the repository root:

```bash
python3 -m pip install -r requirements-theory.txt
python3 research/dependent-hands/verify_fgm_b1_b2.py
```

The same checks run under `make check-theory`. The decimal values in the statement are informational renderings of the certified rational enclosures.

The [all-bet continuation](fgm-critical-curve.md) uses these equations to prove that the transition is unique, varies analytically, has strictly negative derivative, and approaches the two endpoints of the universal window.
