# Distributional laws for the cost of deterministic play at quadratic irrational bets

## Status and source

This is a research derivation from Jaakko Kulhia and Jari Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker* (December 4, 2026), Zenodo record 24840890:

https://zenodo.org/records/24840890

The inputs are its Theorem 15 and Lemma 27. The argument addresses the distributional question in Section 23.1. It has not been formalized in Lean, and no literature-priority claim is made. Numerical experiments are not used as premises.

The main conclusion is that a single ordinary counting-average distribution does **not** exist for any fixed positive quadratic irrational bet. There is a nonconstant family of logarithmic-phase subsequential laws, and there is one logarithmically averaged law.

## 1. Model and statement

Fix a positive quadratic irrational real number $b$. Two distinct cards are dealt uniformly without replacement from $1,\ldots,n$. Both players ante one. Player 1 checks or bets $b$; after a bet Player 2 calls or folds. There are no raises.

Let $V(n)$ be the value per deal and $V_1(n)$ the largest guarantee available to Player 1 using a deterministic strategy. Put

```math
W_1(n)=n(n-1)(V(n)-V_1(n)),\qquad Y_n=W_1(n)/n^{2/3}.
```

Define

```math
D=(b+1)(b+4),\quad \alpha=\frac b{b+2},\quad
\kappa=\frac D{b+2}.
```

Let $\alpha'$ be the conjugate of $\alpha$, and set $d=\alpha-\alpha'$. The covolume-one lattice used below is

```math
\mathcal{L}=
\left\{\left(\frac{p-\alpha't}{d},\,\alpha t-p\right):
p,t\in\mathbb{Z}\right\}.
\tag{1}
```

Write $g_r=\operatorname{diag}(r^{-1},r)$. There is a positive norm-one multiplier unit $\varepsilon>1$ such that $g_\varepsilon\mathcal{L}=\mathcal{L}$. Any such unit may be used; it need not be minimal. Section 3 constructs one.

Set

```math
A=\frac{bD}{(b+2)^2},\qquad B=\frac{(b+2)^2}{D},
\qquad C=bB,
```

```math
F(x,y)=Ax^2+B y_++C y_-,
\quad y_+=\max(y,0),\quad y_-=\max(-y,0).
\tag{2}
```

For $r>0$, let $\mu_r$ be the law of

```math
\min_{v\in g_r\mathcal{L}+Z_r}F(v),
\tag{3}
```

where $Z_r$ is Haar-uniform modulo $g_r\mathcal{L}$.

### Theorem

For every fixed positive quadratic irrational $b$, the following hold.

**Uniform approximation.** If $c=n-\tfrac12$ and $R=c^{1/3}$, then

```math
Y_n=
\min_{v\in g_R\mathcal{L}-(c/(\kappa R),0)}F(v)
+O_b(n^{-2/3}).
\tag{4}
```

**Local laws.** Suppose $h_N$ is a positive integer with
$h_N/N\to0$ and $h_N/N^{1/3}\to\infty$. Define

```math
\rho_N=N^{1/3}
\varepsilon^{-\lfloor\log N/(3\log\varepsilon)\rfloor}
\in[1,\varepsilon).
\tag{5}
```

If $\rho_N\to\rho$, with the endpoints identified, then

```math
\frac1{h_N}\sum_{N<n\le N+h_N}\delta_{Y_n}
\Longrightarrow\mu_\rho.
\tag{6}
```

**Counting-average subsequential laws.** Under the same phase convergence,

```math
\frac1{N-1}\sum_{n=2}^N\delta_{Y_n}
\Longrightarrow\nu_\rho,
\qquad
\nu_\rho=\int_0^1\mu_{\rho s^{1/3}}\,ds
=\frac3{\rho^3}\int_0^\rho r^2\mu_r\,dr.
\tag{7}
```

Both families are weakly continuous and multiplicatively $\varepsilon$-periodic. Every phase occurs, and these are all counting-average subsequential limits.

**Nonconvergence.** Both $\mu_r$ and $\nu_\rho$ are nonconstant. In particular, the counting-average empirical measures do not converge to a single law.

**Logarithmic law.** For $H_N=\sum_{n=2}^N1/n$,

```math
\frac1{H_N}\sum_{n=2}^N\frac1n\delta_{Y_n}
\Longrightarrow\overline\mu,
\qquad
\overline\mu=\frac1{\log\varepsilon}
\int_1^\varepsilon\mu_r\,\frac{dr}{r}.
\tag{8}
```

**Exact common lower tail.** All these laws are atomless and supported in a common compact interval. There is an explicitly characterizable $z_{\ast}>0$ such that, for $0\le z\le z_{\ast}$,

```math
\mu_r([0,z])=\nu_\rho([0,z])=\overline\mu([0,z])
=\mathcal{C}_bz^{3/2},
\tag{9}
```

where

```math
\mathcal{C}_b=
\frac{4(b+1)\sqrt{(b+1)(b+4)}}{3b^{3/2}(b+2)}.
\tag{10}
```

Consequently, for each fixed $z$ in this interval, the ordinary relative frequency of $Y_n\le z$ does converge, even though the full empirical laws do not. Section 9 expresses the endpoint $z_{\ast}$ using a binary quadratic form.

A norm-minus-one multiplier unit may give a shorter distributional period because $F$ is invariant under horizontal reflection; Section 10 makes this precise.

## 2. Exact finite-game input

For integers $p,t\ge0$, put

```math
\sigma=bt-(b+2)p,\qquad
E(p,t)=p(2n-1-p)-(b+2)pt-\sigma_-(n-p-t).
```

Theorem 15 of the source gives

```math
n(n-1)V_1(n)=\max\left(0,\max E(p,t)\right),
\tag{11}
```

where the inner maximum is over

```math
p,t\ge1,\qquad p+t\le n,\qquad -(b+2)\le\sigma\le b.
\tag{12}
```

Let

```math
c=n-\tfrac12,\quad m=p+(b+2)t,\quad
e=c-m,\quad Q(p,t)=bc^2-DE(p,t).
```

If $Q_n$ is the minimum of $bc^2$ and the values $Q(p,t)$ over (12), Lemma 27(c) gives

```math
\left|W_1(n)-Q_n/D\right|\le\Delta_b
\tag{13}
```

for all sufficiently large $n$, with a constant depending only on $b$.

The exact identities in Lemma 27(a) are

```math
Q=be^2+(b+2)\sigma(c+e),\qquad \sigma\ge0,
\tag{14}
```

and, when $\sigma=-s\le0$,

```math
Q=be^2+bse+b(b+2)sc+\frac D2s-(b+1)s^2.
\tag{15}
```

We also need the following consequence of Lemma 27(b): for every fixed $M>0$, a feasible pair with $Q\le Mc^{2/3}$ satisfies, for large $c$,

```math
|e|\le C_{b,M}c^{1/3},\qquad
|\sigma|\le C_{b,M}c^{-1/3}.
\tag{16}
```

Indeed, the source supplies

```math
Q\ge\min\{bc^2/4,\omega|\sigma|(c-1)\},
\qquad \omega=(b+2)\min(b,1/2)>0,
```

and

```math
Q\ge\min\{bc^2/4,b((|e|-(b+2)/2)^+)^2\}.
```

For large $c$, the assumed $Mc^{2/3}$ is smaller than $bc^2/4$, which gives (16). No distributional result is assumed from the source.

## 3. A periodic quadratic lattice

The matrix defining (1) has determinant

```math
\det\begin{pmatrix}1/d&-\alpha'/d\\-1&\alpha\end{pmatrix}=1.
```

Neither coordinate of a nonzero point of $\mathcal{L}$ vanishes, since a vanishing coordinate would express $\alpha$ or $\alpha'$ as a rational number.

Let $M=\mathbb{Z}+\mathbb{Z}\alpha$, and choose a primitive integral equation

```math
a\alpha^2+q\alpha+c_0=0,\qquad
\Delta=q^2-4ac_0>0.
```

The element $a\alpha$ multiplies $M$ into itself: multiplication of its two generators gives $a\alpha$ and $-q\alpha-c_0$. Thus every element of $\mathbb{Z}+\mathbb{Z}(a\alpha)$ is a multiplier.

Choose a nontrivial Pell solution $u^2-\Delta v^2=1$. Since
$2a\alpha+q=\pm\sqrt\Delta$, both

```math
\eta=u+v(2a\alpha+q),\qquad
\eta^{-1}=u-v(2a\alpha+q)
```

belong to the multiplier ring. Choose the sign of $v$ so the first embedding is $\eta=\varepsilon>1$. Its conjugate is $\varepsilon^{-1}>0$. Multiplication by $\eta$ is therefore a bijection of $M$.

Associate to $z=p-\alpha t$ the lattice point $(z'/d,-z)$. Multiplication by $\eta$ acts as

```math
(z'/d,-z)\longmapsto
(\varepsilon^{-1}z'/d,-\varepsilon z)
=g_\varepsilon(z'/d,-z).
```

Hence $g_\varepsilon\mathcal{L}=\mathcal{L}$. In particular, the diagonal orbit lies on the compact loop $g_r\mathcal{L}$, $1\le r\le\varepsilon$.

This construction needs only one preserving positive norm-one unit, not a fundamental one.

## 4. Uniform affine-lattice reduction

Use the conjugate coordinate directly:

```math
x_0=\frac{p-\alpha't}{d},\qquad
\delta=\alpha t-p,\qquad
X=\frac{x_0-c/\kappa}{R},\qquad Y=R\delta,
\quad R=c^{1/3}.
```

The scaled pairs $(X,Y)$ range exactly over the affine lattice in (4). Because $t=x_0+\delta/d$ and $m=\kappa t-\delta$,

```math
t=\frac c\kappa+RX+\frac{Y}{dR},\qquad
\sigma=\frac{(b+2)Y}{R},
```

```math
e=-\kappa RX+\left(1-\frac\kappa d\right)\frac YR.
\tag{17}
```

Substitution into (14)-(15) gives

```math
\frac{Q(p,t)}{DR^2}=F(X,Y)+O_b(R^{-2})
\tag{18}
```

uniformly on every fixed bounded set of $X,Y$. The $e\sigma$ terms are $O_b(1)$, while the principal $\sigma c$ terms are of order $R^2$.

We justify uniform localization before minimizing (18).

First, a bounded basis for $g_r\mathcal{L}$, $1\le r\le\varepsilon$, gives a uniform covering-radius bound: reduce any translate to a fundamental parallelogram. By periodicity, every translate of every $g_R\mathcal{L}$ therefore contains a point with $|X|,|Y|\le K_b$.

For such a point,

```math
t=\frac c\kappa+O_b(R),\qquad
p=\frac{\alpha c}\kappa+O_b(R),\qquad
p+t=\frac{2c}{b+4}+O_b(R).
\tag{19}
```

Since $\alpha,\kappa>0$ and $2/(b+4)<1$, the positivity and sum restrictions in (12) hold for all large $n$. Also $\sigma=O_b(R^{-1})$, so the strip restriction holds. Thus a bounded affine-lattice point gives a feasible pair with $Q\le M_bR^2$. This is eventually smaller than $bc^2$, excluding the separate no-bet candidate.

Any finite-game minimizer now satisfies (16); by (17), its $X,Y$ are uniformly bounded. Conversely, the unconstrained minimum of $F$ on the affine lattice is bounded above by the candidate just constructed. Coercivity of $F$ localizes all its minimizers to a fixed bounded set. Every point in that set is feasible for large $n$, by (19).

Thus (18) compares both minimizations uniformly. Equation (13) adds another $O_b(R^{-2})$. Finally,
$R^2/n^{2/3}=(1-1/(2n))^{2/3}=1+O(n^{-1})$, and the normalized values are bounded. This proves (4).

Equivalently, the lattice of original coordinates $(t,\alpha t-p)$ is a horizontal shear of $\mathcal{L}$; after scaling its shear parameter is $1/(dR^2)$. The direct coordinates (17) avoid needing that additional approximation.

## 5. The torus functional

Let $T=\mathbb{R}^2/\mathcal{L}$, and define

```math
f(r,z)=\min_{v\in\mathcal{L}}F(g_r(v+z)),\qquad z\in T.
\tag{20}
```

On a compact $r$-interval and a compact fundamental parallelogram for $z$, the bounded candidate and coercivity show that only finitely many lattice vectors can minimize. Hence $f$ is jointly continuous and uniformly bounded there. The measure $\mu_r$ is the pushforward of Haar probability measure by $f(r,\cdot)$.

The torus automorphism $g_\varepsilon$ preserves Haar measure, and
$f(\varepsilon r,z)=f(r,g_\varepsilon z)$. Thus $\mu_{\varepsilon r}=\mu_r$. Joint continuity gives weak continuity, and compactness of one phase period gives a common compact support.

For fixed $w$, the event $f(r,z)=w$ lies in the countable union of the level sets $F(g_r(v+z))=w$. Each has area zero: for $w>0$ it lies on parabolic arcs, and for $w=0$ it is a point. Thus every $\mu_r$ is atomless.

## 6. Elementary Fourier averaging

Every nonzero $\ell=(\ell_1,\ell_2)\in\mathcal{L}^*$ has $\ell_1\ne0$. Otherwise evaluation of $(0,\beta)$ on the $p$- and $t$-generators of (1) would give $\beta\in\mathbb{Z}$ and $\beta\alpha\in\mathbb{Z}$, forcing $\beta=0$.

For $c_n=n-\tfrac12$, set

```math
z_{n,k}=-\frac{c_n}{\kappa\varepsilon^k}e_1\pmod{\mathcal{L}}.
```

For a fixed nonzero dual character and any consecutive integer interval $I$, geometric summation gives

```math
\left|\sum_{n\in I}
e^{2\pi i\langle\ell,z_{n,k}\rangle}\right|
\le\frac2{|1-e^{-2\pi i\ell_1/(\kappa\varepsilon^k)}|}
=O_{b,\ell}(\varepsilon^k).
\tag{21}
```

The bound is independent of the starting point and length of $I$. The denominator is asymptotic to a nonzero constant times $\varepsilon^{-k}$.

### Local windows

Fix $k=\lfloor\log N/(3\log\varepsilon)\rfloor$ throughout the window, even if it crosses a phase boundary. Put $r_n=c_n^{1/3}/\varepsilon^k$. Then $r_n-\rho_N\to0$ uniformly because $h_N=o(N)$. Periodicity and (4) yield

```math
Y_n=f(r_n,z_{n,k})+O_b(n^{-2/3}).
\tag{22}
```

For a bounded continuous test function $h$, joint continuity permits replacing $h(f(r_n,z))$ by $h(f(\rho,z))$ uniformly. Approximate the latter torus function uniformly by a trigonometric polynomial. Equation (21) makes every nonconstant Fourier mode have average

```math
O_{b,\ell}(\varepsilon^k/h_N)
=O_{b,\ell}(N^{1/3}/h_N)\to0.
```

The constant mode gives its Haar integral. This proves (6). A boundary crossing is harmless because $k$ stays fixed and $f$ is continuous on a neighborhood of the phase interval; the laws at $1$ and $\varepsilon$ agree.

### Scale blocks with continuous weights

For fixed $1\le a<d_1\le\varepsilon^3$, write $u_n=c_n/\varepsilon^{3k}$ on
$a\varepsilon^{3k}\le c_n\le d_1\varepsilon^{3k}$. Then $r_n=u_n^{1/3}$. For a continuous weight $w$ and bounded continuous $h$,

```math
\varepsilon^{-3k}
\sum_{a\varepsilon^{3k}\le c_n\le d_1\varepsilon^{3k}}
w(u_n)h(Y_n)
\longrightarrow
\int_a^{d_1}w(u)\left(\int h\,d\mu_{u^{1/3}}\right)du.
\tag{23}
```

Indeed, partition the $u$-interval into finitely many short intervals and freeze the continuous $u$-dependence on each. Approximate the resulting torus functions by finite Fourier sums. Every nonconstant mode contributes $O(\varepsilon^k)$ by (21), whereas the scale block has order $\varepsilon^{3k}$ terms. The constant modes give Riemann sums. First let $k\to\infty$, then refine the interval partition and the Fourier approximation. Endpoints tending to limits are also allowed, since their changes affect a vanishing normalized number of summands.

## 7. Counting and logarithmic laws

Suppose $\rho_{N_j}\to\rho$, and put $k_j=\lfloor\log N_j/(3\log\varepsilon)\rfloor$. The top partial scale block has normalized $u$-range $[1,\rho^3]$, up to negligible endpoint errors. Each preceding full block has size smaller by a factor $\varepsilon^3$.

Apply (23) to the top block and finitely many preceding blocks. The omitted older blocks have total counting weight bounded by a geometric tail. Thus, for each continuous $h$,

```math
\begin{aligned}
\lim_{j\to\infty}\frac1{N_j-1}\sum_{n=2}^{N_j}h(Y_n)
=\frac1{\rho^3}\bigg[
&\int_1^{\rho^3}\left(\int h\,d\mu_{u^{1/3}}\right)du\\[2pt]
&+\frac1{\varepsilon^3-1}
\int_1^{\varepsilon^3}\left(\int h\,d\mu_{u^{1/3}}\right)du
\bigg].
\end{aligned}
\tag{24}
```

By multiplicative periodicity, this is
$3\rho^{-3}\int_0^\rho r^2(\int h\thinspace d\mu_r)\thinspace dr$, proving (7). Formula (24) is also a version using only one finite phase period.

Every phase is attained by $N_j=\lfloor\rho^3\varepsilon^{3j}\rfloor$. Compactness of the phase circle gives all subsequential limits. Continuity and periodicity of $\nu_\rho$ follow from its integral formula.

For logarithmic averaging, use $w(u)=1/u$ in (23). Replacing $1/n$ by $1/c_n$ adds a summable error. Each full scale block contributes asymptotically

```math
3\int_1^\varepsilon\left(\int h\,d\mu_r\right)\frac{dr}{r}
```

and has logarithmic weight tending to $3\log\varepsilon$. The final partial block has bounded weight and disappears after division by $H_N$. The average of the errors of the full blocks tends to zero because the individual errors do. This proves (8).

## 8. Geometry proves nonconstancy

Periodicity alone does not prove nonconvergence. We show that the phase genuinely changes the probability law.

Let $K_z=\lbrace F\le z\rbrace $. The CDF of $\mu_r$ is the quotient area of its image under projection to $\mathbb{R}^2/(g_r\mathcal{L})$:

```math
\mu_r([0,z])=\operatorname{area}(\pi_r(K_z)).
\tag{25}
```

The torus has area one. The sign change in expressing the event that an affine lattice meets $K_z$ does not affect quotient area.

### The difference body

Put $M=\max(B,C)$, $m=\min(B,C)$. For $X,Y\ge0$, let $\tau(X,Y)$ be the least $z$ with $(X,Y)\in K_z-K_z$. For $X>0$,

```math
\tau(X,Y)=
\begin{cases}
\displaystyle \frac{BC}{B+C}Y+
\frac{ABC}{(B+C)^2}X^2,
&\displaystyle Y\ge\frac{A(M-m)}{m(B+C)}X^2,\\[6pt]
\displaystyle\frac{(AX^2+mY)^2}{4AX^2},
&\displaystyle 0\le Y\le\frac{A(M-m)}{m(B+C)}X^2.
\end{cases}
\tag{26}
```

Also $\tau(0,Y)=BCY/(B+C)$ and $\tau(X,0)=AX^2/4$.

To derive this, set $q_0=\sqrt{z/A}$. At $|x|\le q_0$, the upper and lower boundaries of $K_z$ are
$u_z(x)=(z-Ax^2)/B$ and $\ell_z(x)=(Ax^2-z)/C$.
The largest vertical difference at horizontal difference $X$ is

```math
H_z(X)=\max_{X-q_0\le x\le q_0}
\bigl(u_z(x)-\ell_z(x-X)\bigr).
```

The unconstrained maximizer is $x=BX/(B+C)$, admissible when $X\le(B+C)q_0/M$. Hence

```math
H_z(X)=
\begin{cases}
\displaystyle\frac{B+C}{BC}z-\frac{A}{B+C}X^2,
&\displaystyle X\le\frac{B+C}{M}\sqrt{z/A},\\[6pt]
\displaystyle\frac{2X\sqrt{Az}-AX^2}{m},
&\displaystyle\frac{B+C}{M}\sqrt{z/A}\le X\le2\sqrt{z/A}.
\end{cases}
\tag{27}
```

Solving $Y=H_z(X)$ gives (26). The difference body is symmetric in each coordinate, so absolute coordinates suffice.

### First overlap varies with the phase

Define

```math
\delta(r)=
\min_{v\in\mathcal{L}\setminus\{0\}}
\tau(|v_x|/r,r|v_y|).
\tag{28}
```

The minimum is positive, attained, and continuous. On a compact $r$-interval choose one fixed nonzero vector to bound $\delta$ above by $M_0$. Every minimizing vector belongs to
$\bigcup_r g_r^{-1}(K_{M_0}-K_{M_0})$, a compact set containing only finitely many lattice points. This also proves continuity by a finite minimum. The function is multiplicatively periodic.

Put $r=e^s$. For a fixed vector with both coordinates nonzero, the first branch of (26) becomes

```math
a e^{-2s}+d_1e^s,
```

and the second becomes

```math
a e^{-2s}+d_1e^s+e_1e^{4s},
```

with positive coefficients. The branch changes at most once, since $Y/X^2$ is proportional to $e^{3s}$. Each expression is strictly convex, so each prescribed level has at most two roots on each branch. Axis vectors, were they present, would give a positive multiple of $e^s$ or $e^{-2s}$, also nonconstant.

If $\delta(r)$ were constant on an open interval, local finiteness would cover that interval by finitely many finite level sets. This is impossible. Thus $\delta$ is nonconstant on every open interval.

For $z<\delta(r)$, distinct translates of $K_z$ have disjoint interiors, and

```math
\mu_r([0,z])=\operatorname{area}(K_z).
\tag{29}
```

For $z>\delta(r)$, at least two translates overlap in positive area, so

```math
\mu_r([0,z])<\operatorname{area}(K_z).
\tag{30}
```

For strict positive area, a vector realizing an earlier contact lies in the interior of $K_z-K_z$ when $z$ is strictly increased. Equivalently two interiors intersect; this also follows from (27). Projection then counts some positive area at least twice before quotienting, proving the strict inequality.

Choose $r_1,r_2$ with $\delta(r_1)<\delta(r_2)$, and $z$ between them. Equations (29)-(30) distinguish $\mu_{r_1}$ and $\mu_{r_2}$. Hence the local laws are nonconstant.

If the cumulative laws $\nu_r$ were constant, let
$M_h(r)=\int h\thinspace d\mu_r$ and $N_h(r)=\int h\thinspace d\nu_r$. Continuity and (7) give

```math
\frac d{dr}\bigl(r^3N_h(r)\bigr)=3r^2M_h(r).
```

Constancy of $N_h$ forces $M_h$ to be the same constant. Applying this to every continuous $h$ would force all $\mu_r$ equal, a contradiction. Thus $\nu_r$ is nonconstant, and the ordinary empirical measures do not converge.

## 9. The common lower tail and its exact endpoint

Integration yields

```math
\operatorname{area}(K_z)
=\left(\frac1B+\frac1C\right)
\int_{-\sqrt{z/A}}^{\sqrt{z/A}}(z-Ax^2)\,dx
=\frac4{3\sqrt A}\left(\frac1B+\frac1C\right)z^{3/2}.
```

Substituting $A,B,C=bB$ gives (10). Compactness and positivity give

```math
z_{\ast}=\min_{1\le r\le\varepsilon}\delta(r)>0.
\tag{31}
```

Equations (29) and atomlessness extend the common CDF formula to $0\le z\le z_{\ast}$. Mixtures preserve atomlessness and the common compact support, proving (9). The corresponding density on $0<z<z_{\ast}$ is
$\tfrac32\mathcal{C}_b\sqrt z$.

For a fixed $z$ in this interval, all subsequential laws have the same continuous CDF value. Therefore the full counting sequence of relative frequencies at that $z$ converges to $\mathcal{C}_bz^{3/2}$.

### Arithmetic formula for the endpoint

Retain the primitive equation $a\alpha^2+q\alpha+c_0=0$, with discriminant $\Delta=q^2-4ac_0$. Define

```math
m_Q=
\min_{(p,t)\in\mathbb{Z}^2\setminus\{(0,0)\}}
|ap^2+qpt+c_0t^2|.
\tag{32}
```

This is a positive integer. The quadratic form cannot vanish at a nonzero integer pair because its roots are irrational. For a lattice point in (1),

```math
|v_xv_y|
=\frac{|ap^2+qpt+c_0t^2|}{\sqrt\Delta}.
```

Hence

```math
m_{\mathcal{L}}:=\min_{v\ne0}|v_xv_y|
=\frac{m_Q}{\sqrt\Delta}.
\tag{33}
```

Let

```math
J=\max\{XY:(X,Y)\in K_1-K_1,\ X,Y\ge0\}.
```

Using (27) to maximize $XH_1(X)$ gives

```math
J=
\begin{cases}
\displaystyle
\frac{2(B+C)^2}{3\sqrt3\,\sqrt A\,(BC)^{3/2}},
& M\le3m,\\[7pt]
\displaystyle\frac{32}{27m\sqrt A},
& M\ge3m.
\end{cases}
\tag{34}
```

Here the two expressions agree at $M=3m$. On the first branch the unconstrained maximizer is
$X=(B+C)/\sqrt{3ABC}$, admissible exactly when $M\le3m$. Otherwise the second-branch maximizer is $X=4/(3\sqrt A)$, yielding the second expression.

Since

```math
K_z-K_z=\operatorname{diag}(\sqrt z,z)(K_1-K_1),
```

the largest coordinate product in its first quadrant is $Jz^{3/2}$. For a fixed nonzero lattice vector, the diagonal orbit
$(|v_x|/r,r|v_y|)$, $r>0$, traverses the entire positive hyperbola of product $|v_xv_y|$. This hyperbola meets $K_z-K_z$ if and only if its product is at most $Jz^{3/2}$: necessity is immediate, and sufficiency follows by scaling a maximum-product point inward.

Therefore

```math
\boxed{
z_{\ast}=\left(\frac{m_{\mathcal{L}}}J\right)^{2/3}
=\left(\frac{m_Q}{J\sqrt\Delta}\right)^{2/3}.
}
\tag{35}
```

Minimizing over all $r>0$ is the same as minimizing over a period because of the lattice unit. Thus (35) is exactly (31), not merely a lower bound. Contact at the endpoint causes only zero-area overlaps; alternatively the inclusive endpoint in (9) follows from continuity.

The integer minimum in (32) is effectively a finite computation. Put $M_0=|a|/\sqrt\Delta$, using the lattice vector corresponding to $(p,t)=(1,0)$ to obtain $m_{\mathcal{L}}\le M_0$. Multiply a minimizing lattice vector by a suitable power of its preserving diagonal unit so that

```math
\sqrt{m_{\mathcal{L}}}\le |x|<\varepsilon\sqrt{m_{\mathcal{L}}},
\qquad |y|\le\sqrt{m_{\mathcal{L}}}.
```

Then $|x|\le\varepsilon\sqrt{M_0}$, $|y|\le\sqrt{M_0}$. Since $t=x+y/d$ and $p=\alpha t-y$, some minimizing pair lies in the explicit finite box

```math
|t|\le\left(\varepsilon+\frac1{|d|}\right)\sqrt{M_0},
\qquad
|p|\le |\alpha|\left(\varepsilon+\frac1{|d|}\right)\sqrt{M_0}+\sqrt{M_0}.
```

Enumerating the nonzero integer pairs in this box determines $m_Q$ exactly. The same magnitude argument works for a norm-minus-one unit as in Section 10.

## 10. Norm-minus-one units and the example $b=\sqrt2$

Suppose a preserving unit has first embedding $\varepsilon>1$ and norm $-1$, so its second embedding is $-\varepsilon^{-1}$. Multiplication on the lattice gives

```math
R_xg_\varepsilon\mathcal{L}=\mathcal{L},\qquad
R_x(x,y)=(-x,y).
```

Thus $g_\varepsilon\mathcal{L}=R_x\mathcal{L}$. Since $F(R_xv)=F(v)$, the laws still satisfy $\mu_{\varepsilon r}=\mu_r$, and the theorem is valid with this smaller period.

For the averaging proof, write $R=\varepsilon^kr$. Then
$g_R\mathcal{L}=R_x^kg_r\mathcal{L}$. Applying $R_x^k$ to the affine lattice leaves $F$ unchanged and replaces $z_{n,k}$ by $(-1)^kz_{n,k}$. Equation (21) is unchanged. Hence this smaller period is rigorously justified in both local and cumulative laws.

For $b=\sqrt2$,

```math
\alpha=\sqrt2-1,\quad \alpha'=-\sqrt2-1,\quad
\mathbb{Z}+\mathbb{Z}\alpha=\mathbb{Z}[\sqrt2].
```

The norm-minus-one unit $\varepsilon=1+\sqrt2$ preserves this module. Its allowed deck-scale period is

```math
\varepsilon^3=7+5\sqrt2.
```

The norm-one unit $3+2\sqrt2$ gives a valid but longer period. No minimality assertion is needed.

The other constants simplify to

```math
D=6+5\sqrt2,\quad \kappa=1+2\sqrt2,\quad
A=3-\sqrt2,\quad
B=\frac{2+3\sqrt2}{7},\quad C=\frac{6+2\sqrt2}{7}.
```

The primitive equation is $\alpha^2+2\alpha-1=0$, so $\Delta=8$ and $m_Q=1$. Formula (35) gives

```math
z_{\ast}^3=\frac{27(27\sqrt2-38)}{56},
\qquad
z_{\ast}=0.4458072340825494785\ldots.
```

Also

```math
\mathcal{C}_{\sqrt2}=2.026780773884129\ldots.
```

For example, the ordinary relative frequency of

```math
W_1(n)/n^{2/3}\le 0.4
```

converges to

```math
\mathcal{C}_{\sqrt2}(0.4)^{3/2}
=0.51273948506500485\ldots.
```

This is consistent with the failure of a full limiting distribution: the low-value CDF is phase-independent, while later overlaps depend on phase. The common lower-tail mass at the endpoint is

```math
\mathcal{C}_{\sqrt2}z_{\ast}^{3/2}
=\frac{\sqrt3}{2^{1/4}(1+\sqrt2)}
=0.6032918287851475\ldots.
```

### A concrete set without natural density

The accompanying exact certificate checks the first-overlap levels at phases 1 and sqrt(2):

```math
\delta(1)=\frac{33}{28}-\frac{27\sqrt2}{56}
=0.496718460998686\ldots,
```

```math
\delta(\sqrt2)=-\frac{103}{56}+\frac{181\sqrt2}{112}
=0.446184417763662\ldots.
```

These inequalities can be checked using only eight nonzero integer pairs. For z<=1/2, every vector in K_z-K_z satisfies |X|<9/8 and |Y|<1. At both specified phases the inverse lattice-coordinate formulas imply |p|<2 and |t|<2. Substitution of the eight nonzero pairs in {-1,0,1}^2 into (26) gives the displayed minima. The file [sqrt2_overlap_certificate.py](sqrt2_overlap_certificate.py) performs every comparison exactly in Q(sqrt(2)); the companion numerical note records the coordinate bounds.

At z=47/100, the phase-1 CDF consequently equals the body area, while the phase-sqrt(2) CDF is strictly smaller. Thus M(r)=mu_r([0,47/100]) is nonconstant and continuous. Apply the derivative argument of Section 8 to this CDF (continuity follows from atomlessness). The corresponding cumulative CDF N(r)=nu_r([0,47/100]) cannot be constant either.

It follows that the set

```math
\{n\ge2:W_1(n)/n^{2/3}\le47/100\}
```

has no natural density. Its logarithmic density exists by (8), since the logarithmic limit law is atomless.

## 11. Interpretation and scope

The exponent $2/3$ balances a quadratic displacement cost with a linearly penalized Diophantine mismatch. Quadratic irrationality supplies a periodic diagonal lattice. Within a local window, the affine shift equidistributes over its torus; averaging all preceding sizes produces the weighted phase mixture in (7). Logarithmic weighting averages over full periods.

The laws are specified exactly by a fixed arithmetic lattice, an elementary cost function, and Haar translation. At any fixed phase and bounded level, only finitely many lattice translates affect the CDF, so further pieces can be computed by finite geometric integration. This note does not list every such piece beyond the common lower tail.

The theorem concerns a fixed positive quadratic irrational bet in the one-bet, no-raise model. It does not assert a distribution theorem for all badly approximable bets, all irrational bets, or games with raises. It also does not assert a universal normal or random-lattice law: the phase family retains the arithmetic of its fixed quadratic lattice.

The exact finite-game reduction, elementary Fourier averaging, and geometric nonconstancy argument prove the assertions above. Formal verification and a literature-priority audit remain separate tasks.
