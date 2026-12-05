# Nonconstancy of the lattice phase distribution

This note supplies the geometric step needed to distinguish a periodic family of distributional limits from an ordinary Cesaro limit. It is a research derivation; no literature-priority or proof-assistant verification claim is made.

## 1. Setup

Let A,B,C>0 and

```math
F(x,y)=Ax^2+B y_++C y_-,\qquad K_z=\{F\le z\}.
```

Let Lambda be any full-rank lattice in R^2, of covolume d, and put

```math
g_s=\operatorname{diag}(e^{-s},e^s),\qquad \Lambda_s=g_s\Lambda.
```

For U_s uniform modulo Lambda_s, let mu_s be the law of

```math
\min_{v\in\Lambda_s}F(v+U_s).
```

Then s -> mu_s is not constant on any nonempty open interval. In particular, if Lambda_s is periodic in s, it gives a genuine nonconstant periodic family of laws.

## 2. Difference-body threshold

Put R=max(B,C), m=min(B,C). Because K_z is symmetric under x -> -x, the difference body K_z-K_z is symmetric separately under x -> -x and y -> -y. Write X=|x|, Y=|y|.

Define tau(X,Y) to be the least z such that (X,Y) belongs to K_z-K_z. For X>0,

```math
\tau(X,Y)=
\begin{cases}
\displaystyle\frac{BC}{B+C}Y+\frac{ABC}{(B+C)^2}X^2,
&\displaystyle Y\ge\frac{A(R-m)}{m(B+C)}X^2,\\[6pt]
\displaystyle\frac{(AX^2+mY)^2}{4AX^2},
&\displaystyle 0\le Y\le\frac{A(R-m)}{m(B+C)}X^2.
\end{cases}
```

For X=0, tau(0,Y)=BCY/(B+C). For Y=0 the displayed formula gives tau(X,0)=AX^2/4 (also when B=C).

### Derivation

Write r=sqrt(z/A). The upper and lower boundary functions of K_z are

```math
u(x)=(z-Ax^2)/B,\qquad l(x)=(Ax^2-z)/C,\qquad |x|\le r.
```

For a horizontal difference 0<=X<=2r, the highest vertical difference is

```math
H_z(X)=\max_{X-r\le x\le r}\bigl(u(x)-l(x-X)\bigr).
```

The unconstrained maximizer is x=BX/(B+C). It is admissible exactly when X<=(B+C)r/R. Therefore

```math
H_z(X)=
\begin{cases}
\displaystyle\frac{B+C}{BC}z-\frac{A}{B+C}X^2,
&\displaystyle X\le\frac{B+C}{R}\sqrt{z/A},\\[6pt]
\displaystyle\frac{2X\sqrt{Az}-AX^2}{m},
&\displaystyle\frac{B+C}{R}\sqrt{z/A}\le X\le2\sqrt{z/A}.
\end{cases}
```

Solving Y=H_z(X) for z yields the formula for tau. The transition occurs at

```math
z=\frac{AR^2X^2}{(B+C)^2},\qquad
Y=\frac{A(R-m)X^2}{m(B+C)}.
```

## 3. The first-overlap threshold varies with phase

Define

```math
\delta(s)=\min_{v\in\Lambda\setminus\{0\}}\tau(|(g_sv)_x|,|(g_sv)_y|).
```

For a fixed vector with both coordinates nonzero, set X_s=e^{-s}|v_x| and Y_s=e^s|v_y|. On the first branch tau(X_s,Y_s) has the form

```math
a e^{-2s}+d e^s
```

with a,d>0. On the second branch it has the form

```math
a e^{-2s}+d e^s+e e^{4s}
```

with a,d,e>0. The branch condition changes at most once, because Y_s/X_s^2 is a positive constant times e^{3s}. Both expressions are strictly convex, so a fixed level has at most two solutions within each branch. If one coordinate vanishes, tau is a positive multiple of e^s or e^{-2s}, and again has no interval of constancy.

On a compact s-interval, only finitely many lattice vectors can attain delta. Indeed, choose one fixed nonzero vector to get a uniform upper bound M on delta. Every minimizing vector satisfies g_sv in K_M-K_M, so v lies in a fixed compact set; a lattice has finitely many points in that set.

If delta were constant on an open interval, that interval would therefore be covered by finitely many level sets of the functions above, each finite. This is impossible. Thus delta is not constant on any open interval.

## 4. Different thresholds imply different probability laws

The cumulative distribution function of mu_s is

```math
\mu_s([0,z])=\frac1d\operatorname{area}\bigl(\pi_s(K_z)\bigr),
```

where pi_s projects onto R^2/Lambda_s, and the area is the natural quotient area.

For z<delta(s), different lattice translates of K_z have disjoint interiors, hence

```math
\mu_s([0,z])=\operatorname{area}(K_z)/d.
```

For z>delta(s), at least two translates overlap in a set of positive area. Consequently

```math
\mu_s([0,z])<\operatorname{area}(K_z)/d.
```

Choose phases s_1,s_2 with delta(s_1)<delta(s_2), and z strictly between the two thresholds. The CDFs at z differ, proving mu_(s_1) != mu_(s_2).

The common small-z expression is explicit:

```math
\operatorname{area}(K_z)
=\frac4{3\sqrt A}\left(\frac1B+\frac1C\right)z^{3/2}.
```

Every mu_s has a continuous CDF: the event that the minimum equals z is contained in a countable union of translates of the zero-area curve F=z. On a compact family of lattices, the minimum is uniformly bounded above and depends continuously on lattice basis and torus coordinate, so s -> mu_s is weakly continuous.

## 5. Cesaro mixing does not erase the phase

Suppose the local-scale law for n near exp(3s) is mu_s, periodic with period P>0. The full Cesaro subsequential law is

```math
\nu_s=\int_0^1\mu_{s+(\log t)/3}\,dt
=3\int_0^\infty e^{-3u}\mu_{s-u}\,du.
```

For any continuous test function f, let M_f(s)=int f dmu_s and N_f(s)=int f dnu_s. Then

```math
N_f'(s)=3\bigl(M_f(s)-N_f(s)\bigr).
```

If nu_s were constant in s, this identity would force M_f(s) to be constant for every f, hence mu_s constant, contradicting Section 4. Thus the Cesaro subsequential family is also genuinely nonconstant.

Consequently, once the affine-lattice reduction and phase equidistribution are established for quadratic irrational poker bets, the ordinary empirical measures over 1<=n<=N cannot converge. The correct replacements are the complete phase-indexed subsequential family and the logarithmic average

```math
\overline\mu=\frac1P\int_0^P\mu_s\,ds
=\frac1P\int_0^P\nu_s\,ds.
```

## 6. Explicit common lower-tail interval for the quadratic lattice

Suppose alpha is a real quadratic irrational with primitive minimal polynomial

```math
a\alpha^2+q\alpha+c=0,\qquad \Delta=q^2-4ac>0,
```

and let alpha' be its conjugate. For the covolume-one lattice

```math
\Lambda=\left\{\left(\frac{p-\alpha't}{\alpha-\alpha'},\ \alpha t-p\right):p,t\in\mathbb{Z}\right\},
```

put

```math
m_Q=\min_{(p,t)\in\mathbb{Z}^2\setminus\{(0,0)\}}
|ap^2+qpt+ct^2|.
```

This minimum exists and is a positive integer: the form never vanishes at a nonzero integer pair because alpha is irrational, and its nonzero absolute values form a nonempty subset of the positive integers. In particular m_Q<=|a|, by taking (p,t)=(1,0).

The coordinate product is

```math
xy=-\frac{ap^2+qpt+ct^2}{a(\alpha-\alpha')},
```

and |a(alpha-alpha')|=sqrt(Delta). Hence

```math
m_\Lambda:=\min_{v\in\Lambda\setminus\{0\}}|v_xv_y|
=\frac{m_Q}{\sqrt\Delta}>0.
```

Define

```math
J=\max\{XY:(X,Y)\in K_1-K_1,\ X,Y\ge0\}.
```

With R=max(B,C), m=min(B,C), direct maximization of X H_1(X) gives

```math
\boxed{
J=\begin{cases}
\displaystyle\frac{2(B+C)^2}{3\sqrt3\sqrt A(BC)^{3/2}},&R\le3m,\\[7pt]
\displaystyle\frac{32}{27m\sqrt A},&R\ge3m.
\end{cases}}
```

The two expressions agree when R=3m. In the inner branch the maximizing X is (B+C)/sqrt(3ABC), admissible exactly when R<=3m. In the outer branch it is 4/(3sqrt A), admissible exactly when R>=3m.

The diagonal flow preserves |xy| and, for a fixed nonzero vector, passes through every positive coordinate pair with the same absolute product. Moreover,

```math
K_z-K_z=\operatorname{diag}(\sqrt z,z)(K_1-K_1),
```

so its maximum absolute coordinate product is J z^(3/2). It follows that

```math
\boxed{
\delta_*:=\min_{s\in\mathbb{R}}\delta(s)
=\left(\frac{m_\Lambda}{J}\right)^{2/3}
=\left(\frac{m_Q}{J\sqrt\Delta}\right)^{2/3}.}
```

This is a minimum, not merely an infimum: choose a lattice vector attaining m_Q and diagonal-flow time that carries its absolute coordinates to the maximizing-product point of the appropriately scaled difference body. If the lattice flow is periodic, that phase has a representative in any full period.

The CDF equality therefore holds for every phase on the explicit interval

```math
0\le z\le\delta_*.
```

The upper endpoint is included: at first contact, intersections of distinct translates have empty interior and hence zero area. For the quadratic irrational poker bet b, with D=(b+1)(b+4), A=bD/(b+2)^2, B=(b+2)^2/D, C=bB, the common lower-tail coefficient is

```math
\boxed{c_b=\frac{4(b+1)\sqrt D}{3b^{3/2}(b+2)}.}
```

Thus every local law, every ordinary Cesaro subsequential law, and the logarithmic average satisfy P(Z<=z)=c_b z^(3/2) throughout this interval.

For b=sqrt(2), alpha=b/(b+2)=sqrt(2)-1, its polynomial is alpha^2+2alpha-1, Delta=8, and m_Q=1. Consequently m_Lambda=1/(2sqrt(2)).
