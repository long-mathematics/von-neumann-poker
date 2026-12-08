# Independent audit: ordinary empirical nonconvergence for every badly approximable bet

## Verdict and scope

I checked Sections 6–8 of [irrational_growth_and_distribution_theorem.md](../../../research/history/irrational_growth_and_distribution_theorem.md), the full difference-body calculation in [phase_nonconstancy_proof.md](../../../research/quadratic-bets/phase_nonconstancy_proof.md), and the exact input from Lemma 27 of Kulhia–Kuikanmäki. I found no substantive gap in the bounded-type nonconvergence theorem. In particular, no step requires periodic continued fractions, a quadratic conjugate, or a quadratic field unit.

The theorem is conditional only on the exact finite-game identities already proved in the source, and on the usual elementary estimates for continued fractions. The following expanded argument makes the compactness, basis choice, weak-limit identification, and geometric nonconstancy precise. It is an ordinary mathematical audit, not a proof-assistant verification or a publication-priority check.

## 1. Statement

Let $b>0$, $\alpha=b/(b+2)$, $D=(b+1)(b+4)$ and $\kappa=D/(b+2)$. Assume that $\alpha$ is badly approximable, meaning that

```math
\inf_{q\ge1}q\|q\alpha\|=c_\alpha>0.
```

Define

```math
Y_n=\frac{W_1(n)}{n^{2/3}},\qquad
P_N=\frac1{N-1}\sum_{n=2}^N\delta_{Y_n},
```

```math
L_\alpha=\{(t,\alpha t-p):p,t\in\mathbb{Z}\},\qquad
g_r=\operatorname{diag}(r^{-1},r),
```

and

```math
F(x,y)=Ax^2+B y_++C y_-,\qquad
A=\frac{bD}{(b+2)^2},\quad B=\frac{(b+2)^2}{D},\quad C=bB.
```

For a covolume-one lattice $\Lambda$, let $\mu_\Lambda$ be the law of

```math
\min_{v\in\Lambda+U}F(v),
```

where $U$ is Haar-uniform modulo $\Lambda$, and set

```math
\nu_\Lambda=\int_0^1\mu_{g_{s^{1/3}}\Lambda}\,ds.
```

Let $\Omega_\alpha$ be the set of subsequential limits of $g_RL_\alpha$ as $R\to\infty$. Then $\Omega_\alpha$ is nonempty and compact, and

```math
\boxed{\operatorname{Lim}(P_N)=\{\nu_\Lambda:\Lambda\in\Omega_\alpha\}.}
```

This set contains at least two distinct probability measures. Consequently the ordinary empirical laws $P_N$ do not converge.

## 2. Compactness without a dynamics theorem

Choose consecutive convergent denominators $q_k\le R<q_{k+1}$. The two column vectors

```math
\left(q_k/R,\,R(q_k\alpha-p_k)\right),\qquad
\left(q_{k+1}/R,\,R(q_{k+1}\alpha-p_{k+1})\right)
```

form a basis of $g_RL_\alpha$ with determinant $\pm1$. Bounded partial quotients give $q_{k+1}/q_k\le K$, so their first coordinates are bounded. The convergent-error inequalities bound both second coordinates by one in absolute value. Reverse one column when needed to make the determinant one.

Thus the lattices have representatives in a compact set of matrices $B\in\operatorname{SL}_2(\mathbb{R})$ with uniformly bounded entries and inverses. This provides both compactness and a uniform covering-radius bound.

The same limit set is obtained by restricting $R$ to $N^{1/3}$: for any $R_j\to\infty$, choose $N_j=\lfloor R_j^3+1/2\rfloor$, so $N_j^{1/3}/R_j\to1$. The associated diagonal matrices converge to the identity.

## 3. The affine approximation and its error

Put $c=n-1/2$, $R=c^{1/3}$, $t_0=c/\kappa$, and for a lattice point $(p,t)$ write

```math
X=(t-t_0)/R,\quad Y=R(\alpha t-p),\quad
e=-\kappa RX+Y/R,\quad \sigma=(b+2)Y/R.
```

These are precisely the points of

```math
g_RL_\alpha-\left(c/(\kappa R),0\right).
```

The source's exact polynomial identities, expanded without the completed square, are

```math
Q=be^2+(b+2)\sigma(c+e)\qquad(\sigma\ge0),
```

```math
Q=be^2+bse+b(b+2)sc+(D/2)s-(b+1)s^2
\qquad(\sigma=-s\le0).
```

Substituting the scaled variables yields

```math
\frac{Q}{DR^2}=F(X,Y)+O_b(R^{-2})
```

uniformly on any fixed bounded set of $(X,Y)$. In the negative branch the additional linear term is $O_b(R^{-3})$, which is absorbed in the displayed error. The leading coefficients are exactly $A,B,C$ above.

Every translated lattice has a uniformly bounded point, by compactness of the basis representatives. That point corresponds to

```math
t=c/\kappa+O_b(R),\quad p=\alpha c/\kappa+O_b(R),\quad
p+t=2c/(b+4)+O_b(R),\quad \sigma=O_b(R^{-1}).
```

For all sufficiently large $n$ these satisfy the source's admissibility constraints

```math
p,t\ge1,\qquad p+t\le n,\qquad -(b+2)\le\sigma\le b.
```

It follows that the finite minimum $Q_n$ is $O_b(R^2)$ and is strictly below the no-bet value $bc^2$. In fact $Q_n<bc^2/4$ for large $n$. Lemma 27(b) then gives $|\sigma|=O_b(R^{-1})$ and $|e|=O_b(R)$ for every minimizing pair, so every such pair has bounded $(X,Y)$.

Conversely, coercivity of $F$ and the same covering bound imply that every lattice minimizer has bounded $(X,Y)$; it is therefore admissible for the finite game. Comparing minima and using $W_1(n)=Q_n/D+O_b(1)$ proves

```math
\boxed{
Y_n=\min_{v\in g_RL_\alpha-(c/(\kappa R),0)}F(v)+O_b(n^{-2/3}).
}
```

Replacing $c^{2/3}$ by $n^{2/3}$ contributes $O_b(n^{-1})$, smaller than the displayed error. This also proves a common compact support bound for the empirical laws, after enlarging it to include finitely many initial deck sizes.

## 4. Moving-basis equidistribution

Suppose $R_j=N_j^{1/3}$ and $g_{R_j}L_\alpha\to\Lambda$. Choose convergent basis representatives $B_j\to B$ with $\Lambda=B\mathbb{Z}^2$. This can be justified in either of two elementary ways: use a local section of the lattice quotient near the limit; or extract convergent subsequences from the bounded basis representatives and note that the resulting answer depends only on the lattice, not on its basis. The latter argument recovers convergence along the whole originally specified lattice-convergent subsequence, since every further subsequence has the same identified law.

Set

```math
z_{n,j}=-\frac{n-1/2}{\kappa R_j}B_j^{-1}e_1
\pmod{\mathbb{Z}^2}.
```

For a fixed nonzero $m\in\mathbb{Z}^2$, the dual vector

```math
w_j=B_j^{-T}m
```

is uniformly bounded and has the form

```math
w_j=\left(R_j(p_j-q_j\alpha),q_j/R_j\right),\qquad
p_j,q_j\in\mathbb{Z}.
```

The case $q_j=0$ is impossible for large $j$: a nonzero such vector would have first coordinate at least $R_j$ in magnitude. For $q_j\ne0$,

```math
|(w_j)_1(w_j)_2|
=|q_j(p_j-q_j\alpha)|\ge c_\alpha.
```

Thus, for this fixed mode, there are constants $a_m,A_m>0$ with

```math
a_m\le |(w_j)_1|\le A_m.
```

In particular the frequency $(w_j)_1/(\kappa R_j)$ tends to zero, but has magnitude at least a positive multiple of $R_j^{-1}$. Geometric summation gives, uniformly in every interval $I$ of consecutive integers,

```math
\left|\sum_{n\in I}
e^{2\pi i\langle m,z_{n,j}\rangle}\right|
\le \frac{2}{|1-e^{-2\pi i(w_j)_1/(\kappa R_j)}|}
=O_{b,m}(R_j).
```

This avoids any unproved uniform-in-frequency equidistribution claim: only a fixed finite Fourier approximation is used at any given accuracy.

For $\eta N_j\le n\le N_j$, the affine lattice in Section 3 is exactly

```math
g_{((n-1/2)/N_j)^{1/3}}
B_j(\mathbb{Z}^2+z_{n,j}).
```

For bounded continuous $h$, the associated function of the slow scale $r$ and torus coordinate $z$ is continuous and converges uniformly as $B_j\to B$, on $r\in[\eta^{1/3}/2,2]$ and $z\in\mathbb{R}^2/\mathbb{Z}^2$. Indeed a uniform cost bound and coercivity restrict all minimizing integer vectors to a single finite set on this compact parameter region.

Partition $n/N_j\in[\eta,1]$ into finitely many short intervals and freeze $r$ on each. Approximate each frozen torus function uniformly by a finite trigonometric polynomial. Every nonzero mode contributes $O(R_j)$ and vanishes after division by $N_j=R_j^3$; the constant modes converge to the Haar average. First refine the partition, then let $\eta\downarrow0$. Boundedness of $h$ controls the omitted initial prefix.

Therefore

```math
P_{N_j}\Longrightarrow\nu_\Lambda
=\int_0^1\mu_{g_{s^{1/3}}\Lambda}\,ds.
```

This proves the complete description of the cluster set in Section 1.

## 5. Nonconstancy for every full-rank lattice

This step is valid for arbitrary positive $A,B,C$ and any full-rank lattice of covolume $d>0$.

Let $K_z=\lbrace F\le z\rbrace $, $M=\max(B,C)$ and $m=\min(B,C)$. The difference body is symmetric in both coordinates, even when $K_z$ is not vertically symmetric. This follows from horizontal symmetry of $K_z$ together with central symmetry of every difference body.

At horizontal displacement $X\ge0$, the largest vertical displacement in $K_z-K_z$ is

```math
H_z(X)=\max_{X-\sqrt{z/A}\le x\le\sqrt{z/A}}
\left(\frac{z-Ax^2}{B}-\frac{A(x-X)^2-z}{C}\right).
```

The unconstrained maximizer is $x=BX/(B+C)$. It is admissible exactly when $X\le(B+C)\sqrt{z/A}/M$. Thus

```math
H_z(X)=
\begin{cases}
\dfrac{B+C}{BC}z-\dfrac{A}{B+C}X^2,
&X\le\dfrac{B+C}{M}\sqrt{z/A},\\[4pt]
\dfrac{2X\sqrt{Az}-AX^2}{m},
&\dfrac{B+C}{M}\sqrt{z/A}\le X\le2\sqrt{z/A}.
\end{cases}
```

Solving $Y=H_z(X)$ gives the least $z$ with $(X,Y)\in K_z-K_z$:

```math
\tau(X,Y)=
\begin{cases}
\dfrac{BC}{B+C}Y+\dfrac{ABC}{(B+C)^2}X^2,
&Y\ge\dfrac{A(M-m)}{m(B+C)}X^2,\\[5pt]
\dfrac{(AX^2+mY)^2}{4AX^2},
&0\le Y\le\dfrac{A(M-m)}{m(B+C)}X^2.
\end{cases}
```

For $X=0$ use $\tau(0,Y)=BCY/(B+C)$. The formulas agree at the branch boundary and give $\tau(X,0)=AX^2/4$, including when $B=C$.

The first-overlap threshold is

```math
\delta_\Lambda(r)=\min_{v\in\Lambda\setminus\{0\}}
\tau(|v_x|/r,r|v_y|).
```

For a vector with nonzero coordinates and $r=e^u$, its threshold has at most two branches. Each is a positive linear combination of either $e^{-2u},e^u$, or $e^{-2u},e^u,e^{4u}$. The branch condition changes at most once, because $Y/X^2$ is a positive constant times $e^{3u}$. Each branch is strictly convex, so it meets a fixed level in at most two points. Axis vectors yield a single positive exponential.

Only finitely many vectors can minimize on a compact interval of $r$: one fixed vector bounds the minimum above, and the bounded difference body at this cost confines every possible minimizing vector to a fixed compact set after undoing $g_r$. A lattice has only finitely many points there. Therefore $\delta_\Lambda$ cannot be constant on an open interval, since that interval would otherwise be covered by finitely many finite level sets.

For $z<\delta_\Lambda(r)$ the translates of $K_z$ have disjoint interiors, and

```math
\mu_{g_r\Lambda}([0,z])=\operatorname{area}(K_z)/d.
```

For $z>\delta_\Lambda(r)$ some translates overlap in positive area, so the equality is strict in the direction $<$. The positive-area statement is justified by strict nesting $K_{z_0}\subset\operatorname{int}K_z$ whenever $0\le z_0<z$, and the convex-body identity

```math
\operatorname{int}(K_z-K_z)
=\operatorname{int}K_z-\operatorname{int}K_z.
```

Choosing $z$ between two distinct values of $\delta_\Lambda$ therefore distinguishes the corresponding laws. Consequently $r\mapsto\mu_{g_r\Lambda}$ is not constant on any open interval.

The law is weakly continuous in $r$: in any fixed basis its minimum is continuous in both $r$ and the torus coordinate, by the finite-minimizer argument, and Haar integration preserves this continuity.

## 6. Why prefix averaging cannot erase the variation

Assume that $P_N\Longrightarrow\nu$, and choose any limit lattice $\Lambda\in\Omega_\alpha$. For every fixed $r>0$,

```math
N'_j=\lfloor r^3N_j\rfloor
```

has scaled lattice converging to $g_r\Lambda$. Hence the preceding prefix-limit theorem implies $\nu_{g_r\Lambda}=\nu$ for every $r>0$.

But a change of variables gives

```math
\nu_{g_r\Lambda}=\frac3{r^3}\int_0^r u^2\mu_{g_u\Lambda}\,du.
```

For bounded continuous $h$, let $M_h(u)=\int h\thinspace d\mu_{g_u\Lambda}$. It is continuous on $(0,\infty)$ and bounded. Thus

```math
r^3\int h\,d\nu=3\int_0^r u^2M_h(u)\,du
```

may be differentiated for every $r>0$, giving $M_h(r)=\int h\thinspace d\nu$. Since bounded continuous functions determine probability measures, $\mu_{g_r\Lambda}$ would be independent of $r$, contradicting Section 5.

This proves nonconvergence without any periodicity assumption.

## 7. Optional consequence: a stable small lower tail

The compact limit set $\Omega_\alpha$ is invariant under every $g_r$, $r>0$, by the same rescaling of $N_j$. The first-overlap threshold is continuous and positive on this compact set, so it has a positive minimum. Choose $z_0>0$ strictly below that minimum. Therefore all local laws, and all prefix subsequential laws, share the formula

```math
\Pr(Y\le z)=\frac4{3\sqrt A}\left(\frac1B+\frac1C\right)z^{3/2}
\qquad(0\le z\le z_0).
```

The boundary curves have area zero, so these laws have no atoms and weak convergence gives convergence of the CDF at every fixed $z$ in this range. It follows that sufficiently small normalized-loss sublevel sets have a natural density even though the entire empirical distribution does not converge. This corollary is valid for every badly approximable bet; quadratic irrationality is only needed for the more explicit periodic description.
