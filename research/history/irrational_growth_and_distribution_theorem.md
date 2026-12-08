# Irrational bet sizes: sharp growth and failure of an ordinary distribution

> **Historical proof draft.** The authoritative consolidated proof, including later refinements and audits, is the [main manuscript](../../papers/diophantine-distributions/poker_diophantine_distribution.pdf).

## Status and source

This is a research derivation from Theorem 15 and Lemma 27 of Jaakko Kulhia and Jari Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker*, Zenodo record 24840890, https://zenodo.org/records/24840890. It addresses the growth and distribution questions in Section 23.1. It is a research proof, not a literature-priority claim or a Lean-verified result.

The conclusions are stronger than a quadratic-only statement. For every irrational bet, the ordinary counting distributions of the normalized loss fail to converge. For unbounded continued-fraction coefficients there are prefixes along which the entire probability mass escapes to infinity. For bounded coefficients the normalized loss is bounded, but its distributions still oscillate.

## 1. Statements

Fix a positive real bet $b$, in the distinct-card, no-raise model of the source, and put

```math
W(n)=W_1(n)=n(n-1)(V(n)-V_1(n)),\qquad Y_n=W(n)/n^{2/3}.
```

Write

```math
\alpha=\frac b{b+2},\qquad D=(b+1)(b+4),\qquad
\kappa=\frac D{b+2}.
```

For irrational $b$, let $p_k/q_k$ be the convergents of $\alpha$, and define

```math
\omega(\alpha)=\limsup_{k\to\infty}\frac{\log q_{k+1}}{\log q_k}
=\mu(\alpha)-1\in[1,\infty],
```

where $\mu$ denotes irrationality exponent.

### Theorem A: growth

For every irrational $b>0$,

```math
\boxed{W(n)=o_b(n).}
\tag{A1}
```

The complete upper-growth exponent is

```math
\boxed{
\limsup_{n\to\infty}\frac{\log(1+W(n))}{\log n}
=\frac{2\omega(\alpha)}{1+2\omega(\alpha)}
=\frac{2(\mu(\alpha)-1)}{2\mu(\alpha)-1}.
}
\tag{A2}
```

The value is interpreted as $1$ when $\mu=\infty$. The source's bounded subsequence also gives

```math
\liminf_{n\to\infty}\frac{\log(1+W(n))}{\log n}=0.
\tag{A3}
```

The exponent $2/3$ has the following sharp uniform criterion:

```math
\boxed{
W(n)=O_b(n^{2/3})
\quad\Longleftrightarrow\quad
\alpha\text{ is badly approximable}.
}
\tag{A4}
```

More generally, for every fixed $2/3\le\gamma<1$, put $a=\gamma/(2(1-\gamma))$. Then the following three conditions are equivalent:

```math
\boxed{
W(n)=O(n^\gamma)
\quad\Longleftrightarrow\quad
q_{k+1}=O(q_k^a)
\quad\Longleftrightarrow\quad
\inf_{q\ge1}q^a\|q\alpha\|>0.
}
\tag{A4'}
```

The constants may depend on the fixed $b$ and $\gamma$. Thus (A4) is the endpoint $\gamma=2/3$ of a complete criterion for uniform sublinear power bounds.

For a convergent denominator pair $q=q_k$, $q'=q_{k+1}$, set $N_k=q(q')^2$. There are constants $c_b,C_b>0$ such that

```math
W(n)\le C_b(q')^2\qquad(N_k\le n\le2N_k),
\tag{A5}
```

and at least $(\tfrac12+o(1))N_k$ integers in this interval satisfy

```math
W(n)\ge c_b(q')^2.
\tag{A6}
```

The notation in (A6) means that an explicitly described subset has cardinality $(1/2+o(1))N_k$; the entire set satisfying the inequality may be larger.

### Theorem B: distributional classification

Let

```math
P_N=\frac1{N-1}\sum_{n=2}^N\delta_{Y_n}.
```

Then

```math
\boxed{
P_N\text{ converges weakly as a probability measure}
\quad\Longleftrightarrow\quad b\in\mathbb{Q}.
}
\tag{B1}
```

For rational $b$, the limit is the point mass at zero, since the source proves $W(n)=O_b(1)$.

For irrational $b$ with unbounded continued-fraction coefficients, choose any convergent subsequence with $q_{k+1}/q_k\to\infty$ and put $N_k=q_kq_{k+1}^2$. For every fixed $M<\infty$,

```math
\boxed{
P_{N_k}([0,M])\longrightarrow0.
}
\tag{B2}
```

Thus these prefix laws escape to infinity in probability, and the family $(P_N)$ is not tight.

For badly approximable irrational $b$, the laws have common compact support, but are nonconvergent. All their subsequential limits are described in Section 7 by an affine-lattice functional and the compact diagonal-orbit limit set. Quadratic irrationality supplies the more explicit periodic version developed in the companion quadratic-distribution note.

## 2. Exact finite-game input

Let

```math
c=n-\tfrac12,\qquad t_0=c/\kappa.
```

For integers $p,t$, put

```math
\delta=\alpha t-p,\qquad \sigma=(b+2)\delta,
\qquad m=p+(b+2)t=\kappa t-\delta,
```

```math
e=c-m=-\kappa(t-t_0)+\delta,
\qquad Q(p,t)=bc^2-DE(p,t).
```

The admissible pairs in Theorem 15 satisfy

```math
p,t\ge1,\quad p+t\le n,\quad -(b+2)\le\sigma\le b.
\tag{1}
```

Let $Q_n$ be the minimum of $bc^2$ and the $Q(p,t)$ over (1). Lemma 27(c) gives, for all sufficiently large $n$,

```math
Q_n/D-\Delta_b\le W(n)\le Q_n/D,
\qquad
\Delta_b=\frac{bD}{4(b+2)^2}+\frac14.
\tag{2}
```

Lemma 27(b) gives

```math
Q\ge\min\{bc^2/4,\ \varpi_b|\sigma|(c-1)\},
\qquad \varpi_b=(b+2)\min(b,1/2)>0,
\tag{3}
```

```math
Q\ge\min\{bc^2/4,\ b((|e|-(b+2)/2)^+)^2\},
\tag{4}
```

and

```math
Q\le b(|e|+(b+2)/2)^2
+(b+1)(b+2)|\sigma|(c+|e|+1).
\tag{5}
```

In particular, if an optimizing pair has $Q_n<bc^2/4$, then

```math
|\delta|\le C_bQ_n/n,
\qquad |e|\le C_b(1+\sqrt{Q_n}),
\qquad |t-t_0|\le C_b(1+\sqrt{Q_n}).
\tag{6}
```

The last bound uses $t-t_0=(\delta-e)/\kappa$ and $|\delta|\le1$ on the strip (1).

## 3. A convergent-denominator upper bound

For every sufficiently large convergent denominator $q=q_k$, and every $n\ge C_bq$,

```math
\boxed{W(n)\le C_b(q^2+n/q).}
\tag{7}
```

The constant is independent of $k$ and $n$. To prove this, use the usual convergent estimate

```math
|\alpha-p_k/q_k|<1/(q_kq_{k+1}).
```

In any block of $q_k$ consecutive integers $t$, the points $\alpha t$ modulo one lie within distance $1/q_{k+1}$ of a translated equally spaced $q_k$-point grid. Therefore the block contains a $t$ with

```math
\|\alpha t\|\le\frac1{2q_k}+\frac1{q_{k+1}}\le\frac3{2q_k}.
\tag{8}
```

Take a block immediately to the left of $t_0$, and let $p$ be the nearest integer to $\alpha t$. Then

```math
|t-t_0|\le q_k+1,\quad
|\delta|\le3/(2q_k),\quad |e|\le\kappa(q_k+1)+3/(2q_k).
```

For $q_k$ sufficiently large the strip condition holds. For $n\ge C_bq_k$, positivity holds, and

```math
p+t\le(1+\alpha)t_0+\tfrac12
=\frac{2c}{b+4}+\tfrac12<n.
```

Apply (5) and (2) to get (7).

Fixing an arbitrarily large convergent denominator $q_k$ in (7) gives

```math
\limsup_{n\to\infty}W(n)/n\le C_b/q_k.
```

Letting $k\to\infty$ proves (A1).

For the exponent upper bound, suppose $\omega<\infty$, and choose $\gamma>\omega$. Eventually $q_{k+1}\le q_k^\gamma$. Given large $n$, take the first denominator $q_{k+1}$ above $n^{1/(2\gamma+1)}$. Then

```math
n^{1/(2\gamma+1)}<q_{k+1}\le n^{\gamma/(2\gamma+1)}.
```

Equation (7) gives $W(n)\ll_{b,\gamma}n^{2\gamma/(2\gamma+1)}$. Let $\gamma\downarrow\omega$. If $\omega=\infty$, the source's bound $W(n)=O_b(n)$, or (A1), gives the required upper exponent one.

If the partial quotients are bounded, consecutive denominators have bounded ratio; taking a denominator comparable with $n^{1/3}$ in (7) also reproves the sufficient direction of (A4).

## 4. A determinant obstruction and large excursions

Fix a convergent $p_k/q_k$, and abbreviate

```math
q=q_k,\quad q'=q_{k+1},\quad
\delta_k=q\alpha-p_k,
\qquad \frac1{q+q'}<|\delta_k|<\frac1{q'}.
\tag{9}
```

For every integer pair $(p,t)$, the identity

```math
q(\alpha t-p)-\delta_k(t-t_0)
=p_kt-qp+\delta_kt_0
```

implies

```math
d_n:=\|\delta_kt_0\|
\le q|\alpha t-p|+|\delta_k|\,|t-t_0|.
\tag{10}
```

If $Q_n<bc^2/4$, an optimizing pair exists and (6), (9), (10) yield

```math
\boxed{
d_n\le C_b\left(\frac{qQ_n}{n}+
\frac{1+\sqrt{Q_n}}{q'}\right).
}
\tag{11}
```

Set $N=q(q')^2$. On $N\le n\le2N$, if $d_n\ge1/4$, equation (11) forces $Q_n\ge c_b(q')^2$: otherwise its right side is at most $C_b(c_b+\sqrt{c_b}+1/q')$, which is less than $1/4$ for a sufficiently small fixed $c_b$ and large $k$. If $Q_n\ge bc^2/4$, the same conclusion is immediate. By (2), after adjusting the constant,

```math
W(n)\ge c_b(q')^2\quad\text{whenever }N\le n\le2N, d_n\ge1/4.
\tag{12}
```

The upper bound (7), used with denominator $q'$, gives $W(n)\le C_b(q')^2$ throughout this interval, because $n/q'\le2qq'\le2(q')^2$. This proves (A5).

### Counting the phases

For a slope $0<s<1/2$, an interval of $L$ consecutive integers, and any interval $J$ on the circle, uniformly in its endpoints and in the initial phase,

```math
\#\{n:\{sn+\theta\}\in J\}
=|J|L+O(Ls+s^{-1}+1).
\tag{13}
```

One proof compares sampling at integer times with integration over the same time interval. Only steps crossing endpoints of $J$ contribute discrepancy, giving $O(Ls+1)$; integrating over full rotations leaves an error $O(s^{-1})$. The same bound holds for a fixed bounded number of intervals, and for intervals whose endpoints depend on $s,L$.

Here

```math
\delta_kt_0=\frac{\delta_k}{\kappa}(n-\tfrac12),
\qquad s=|\delta_k|/\kappa\asymp_b1/q'.
```

For $L\asymp N=q(q')^2$, the relative error in (13) is $O_b(1/q'+q'/N)=o(1)$. Consequently the condition $d_n\ge1/4$, whose circle interval has length $1/2$, holds for $(1/2+o(1))N$ integers in $[N,2N]$. Equations (12) and (13) prove (A6).

At such integers,

```math
\frac{W(n)}{n^{2/3}}\ge c_b(q'/q)^{2/3}.
\tag{14}
```

Unbounded partial quotients give unbounded $q'/q$, proving the necessary direction of (A4).

For the stronger criterion (A4'), if $W(n)\le K n^\gamma$, equation (12) on $[N,2N]$ gives

```math
(q')^2\ll (q(q')^2)^\gamma,
\qquad q'\ll q^{\gamma/(2(1-\gamma))}=q^a.
```

Conversely assume $q'\le Kq^a$. Given $n$, choose the first convergent denominator $q'$ above $n^{1-\gamma}$. Its predecessor $q$ is at most that threshold, so

```math
n^{1-\gamma}<q'\le K n^{a(1-\gamma)}=K n^{\gamma/2}.
```

Using (7) at $q'$ gives $W(n)\ll (q')^2+n/q'\ll n^\gamma$. Finally, $q'\ll q^a$ is equivalent to $\inf_{q\ge1}q^a\Vert q\alpha\Vert >0$. One direction follows by evaluating the latter bound at convergent denominators and using $\Vert q_k\alpha\Vert <1/q_{k+1}$. For the other, the best-approximation property gives $\Vert q\alpha\Vert \ge\Vert q_k\alpha\Vert >1/(q_k+q_{k+1})$ whenever $q_k\le q<q_{k+1}$. Since $a\ge1$, multiplying by $q^a$ gives a positive uniform lower bound.

The same integers have

```math
\frac{\log(1+W(n))}{\log n}
\ge\frac{2\log q'+O_b(1)}{\log q+2\log q'+O(1)}.
```

Choose convergents realizing the limsup defining $\omega$. This proves the lower bound in (A2), including $\omega=\infty$.

For completeness, the classical identity $\mu(\alpha)=1+\omega(\alpha)$ follows from

```math
\frac1{q_k(q_k+q_{k+1})}<\left|\alpha-\frac{p_k}{q_k}\right|
<\frac1{q_kq_{k+1}},
```

and Legendre's criterion: every reduced rational with approximation error less than $1/(2q^2)$ is a convergent. The convergents determine every approximation exponent strictly above two, and their errors already give exponent at least two.

## 5. Escape to infinity for unbounded partial quotients

Suppose $r_k=q'/q\to\infty$ along a subsequence, and set $N=q(q')^2$. Fix $M\ge0$ and $0<\eta<1$. If

```math
\eta N\le n\le N,\qquad Y_n\le M,
```

then (2) implies

```math
Q_n\le D(Mn^{2/3}+\Delta_b).
\tag{15}
```

This is below $bc^2/4$ uniformly on the displayed interval for large $k$. Substitute (15) into (11):

```math
d_n\le C_{b,M,\eta}\bigl((q/q')^{2/3}+(q/q')^{1/3}\bigr)+o(1)
=:\varepsilon_k\longrightarrow0.
\tag{16}
```

Thus $Y_n\le M$ requires the phase $\delta_kt_0$ to lie in a shrinking neighborhood of the integers. Equation (13), which is uniform in interval endpoints, counts only $o(N)$ such integers in $[\eta N,N]$. Earlier integers contribute at most $\eta N$. Hence

```math
\limsup_kP_{N_k}([0,M])\le\eta.
```

Let $\eta\downarrow0$. This proves (B2), and therefore the unbounded-partial-quotient case of (B1).

## 6. The lattice formulation for badly approximable numbers

Assume now that $\alpha$ is badly approximable. Define the covolume-one lattice

```math
L_\alpha=\{(t,\alpha t-p):p,t\in\mathbb{Z}\},
\qquad g_r=\operatorname{diag}(r^{-1},r).
```

Write

```math
A=\frac{bD}{(b+2)^2},\quad B=\frac{(b+2)^2}{D},\quad C=bB,
\qquad F(x,y)=Ax^2+B y_++C y_-.
\tag{17}
```

### Compact bases

The lattices $g_RL_\alpha$, $R\ge1$, admit bases with uniformly bounded matrix entries and inverses. Indeed choose $q_k\le R<q_{k+1}$. Consecutive convergent vectors

```math
\left(q_k/R,R(q_k\alpha-p_k)\right),\quad
\left(q_{k+1}/R,R(q_{k+1}\alpha-p_{k+1})\right)
```

have determinant $\pm1$. Bounded ratios of consecutive denominators bound both horizontal coordinates; (9) bounds both vertical coordinates. Change the sign of one column if needed to have determinant one. The inverses are bounded because the determinant is one. This gives an explicit compact set of basis matrices.

### Uniform affine-lattice approximation

With $R=c^{1/3}$,

```math
\boxed{
Y_n=\min_{v\in g_RL_\alpha-(c/(\kappa R),0)}F(v)
+O_b(n^{-2/3}).
}
\tag{18}
```

Here and below the constants may depend on the fixed badly approximable number $\alpha$, equivalently on $b$.

For details, put $X=(t-t_0)/R$, $Y=R(\alpha t-p)$. Then

```math
e=-\kappa RX+Y/R,\qquad \sigma=(b+2)Y/R.
```

The exact identities of Lemma 27(a) are

```math
Q=be^2+(b+2)\sigma(c+e)\quad(\sigma\ge0),
```

```math
Q=be^2+bse+b(b+2)sc+(D/2)s-(b+1)s^2
\quad(\sigma=-s\le0).
```

Substitution gives $Q/(DR^2)=F(X,Y)+O_b(R^{-2})$ on every fixed bounded set. Bounded bases give a uniform covering-radius bound, hence every affine lattice has a bounded point. Such a point has

```math
t=c/\kappa+O_b(R),\quad p=\alpha c/\kappa+O_b(R),\quad
p+t=2c/(b+4)+O_b(R),\quad \sigma=O_b(R^{-1}),
```

so it is feasible for all large $n$. It gives $Q_n=O_b(R^2)$, excludes the no-bet candidate, and (3)-(4) localize every finite-game minimizer to bounded $X,Y$. Conversely coercivity of $F$ localizes every lattice minimizer, which is then feasible. Comparing the two minima, applying (2), and replacing $c^{2/3}$ by $n^{2/3}$ proves (18).

## 7. Prefix laws along every lattice-convergent subsequence

For a covolume-one lattice $\Lambda$, let $\mu_\Lambda$ be the law of

```math
\min_{v\in\Lambda+U}F(v),
```

where $U$ is Haar-uniform modulo $\Lambda$. Define

```math
\nu_\Lambda=\int_0^1\mu_{g_{s^{1/3}}\Lambda}\,ds.
\tag{19}
```

If $N_j\to\infty$ and

```math
g_{N_j^{1/3}}L_\alpha\longrightarrow\Lambda,
```

then

```math
\boxed{P_{N_j}\Longrightarrow\nu_\Lambda.}
\tag{20}
```

### Moving-basis Fourier proof

Pass to bounded basis matrices $B_j\to B$ representing these lattices and their limit. Put $R_j=N_j^{1/3}$ and

```math
z_{n,j}=-\frac{c_n}{\kappa R_j}B_j^{-1}e_1\pmod{\mathbb{Z}^2},
\qquad c_n=n-\tfrac12.
```

For a fixed nonzero Fourier mode $m\in\mathbb{Z}^2$, its dual vector

```math
w_j=B_j^{-T}m
\in(g_{R_j}L_\alpha)^*
```

has the form

```math
w_j=(R_j(p-q\alpha),q/R_j),\qquad p,q\in\mathbb{Z}.
\tag{21}
```

The vectors $w_j$ are uniformly bounded. For all sufficiently large $j$, $q\ne0$: otherwise a nonzero such vector has first coordinate of magnitude at least $R_j$. Bad approximability gives a fixed $c_\alpha>0$ with

```math
|(w_j)_1(w_j)_2|=|q(p-q\alpha)|\ge c_\alpha.
```

Thus $|(w_j)_1|$ is bounded above and bounded away from zero for this fixed mode. For every interval $I$ of consecutive integers, geometric summation therefore gives

```math
\left|\sum_{n\in I}e^{2\pi i\langle m,z_{n,j}\rangle}\right|
\le\frac2{|1-e^{-2\pi i(w_j)_1/(\kappa R_j)}|}
=O_{b,m}(R_j).
\tag{22}
```

Fix $0<\eta<1$ and restrict to $\eta N_j\le n\le N_j$. The actual affine lattice in (18) is exactly

```math
g_{(c_n/N_j)^{1/3}}B_j(\mathbb{Z}^2+z_{n,j}).
\tag{23}
```

For a bounded continuous test function $h$, the function

```math
(r,z)\longmapsto
h\left(\min_{v\in\mathbb{Z}^2}F(g_rB(v+z))\right)
```

is continuous on compact $r$-intervals and the torus, and the corresponding functions for $B_j$ converge uniformly. This follows from coercivity and the uniform covering bound: locally only finitely many integer vectors can minimize.

Partition $n/N_j\in[\eta,1]$ into finitely many short intervals, freeze the slow parameter on each, and approximate the resulting torus functions by finite Fourier polynomials. Each nonzero mode contributes $O(R_j)$ by (22), hence vanishes after division by $N_j$. The constant modes give a Riemann integral. Refining the partition yields

```math
\lim_j\frac1{N_j}\sum_{\eta N_j\le n\le N_j}h(Y_n)
=\int_\eta^1\int h\,d\mu_{g_{s^{1/3}}\Lambda}\,ds.
```

The omitted prefix has mass at most $\eta+o(1)$, and $h$ is bounded. Let $\eta\downarrow0$ to obtain (20).

In particular the complete set of prefix-law limits is $\lbrace \nu_\Lambda:\Lambda\in\Omega_\alpha\rbrace $, where $\Omega_\alpha$ is the set of limits of $g_RL_\alpha$ as $R\to\infty$. The set is compact and nonempty. Its lattices, and their full diagonal orbits, have a common compact family of bounded bases.

## 8. Geometric nonconstancy and the bounded-type case

We need a geometric fact valid for every full-rank lattice, not merely a quadratic one.

### Geometric lemma

For any full-rank lattice $\Lambda$ and any $A,B,C>0$, the law $\mu_{g_r\Lambda}$ associated with $F(x,y)=Ax^2+B y_++C y_-$ is not constant on any open interval of $r>0$.

Here is a proof. Set $K_z=\lbrace F\le z\rbrace $, $M=\max(B,C)$, $m=\min(B,C)$. For $X,Y\ge0$, let $\tau(X,Y)$ be the least $z$ with $(X,Y)\in K_z-K_z$. For $X>0$,

```math
\tau(X,Y)=
\begin{cases}
\displaystyle\frac{BC}{B+C}Y+\frac{ABC}{(B+C)^2}X^2,
&\displaystyle Y\ge\frac{A(M-m)}{m(B+C)}X^2,\\[5pt]
\displaystyle\frac{(AX^2+mY)^2}{4AX^2},
&\displaystyle0\le Y\le\frac{A(M-m)}{m(B+C)}X^2.
\end{cases}
\tag{24}
```

Also $\tau(0,Y)=BCY/(B+C)$. To check (24), at horizontal difference $X$, maximize

```math
\frac{z-Ax^2}{B}-\frac{A(x-X)^2-z}{C}
```

over $X-\sqrt{z/A}\le x\le\sqrt{z/A}$. Its unconstrained maximum occurs at $x=BX/(B+C)$; when this point is inadmissible the maximum is at the appropriate endpoint. Solve the resulting maximal vertical difference for $z$. Since $K_z$ is horizontally symmetric, its difference body is symmetric in both coordinates.

Define the first-overlap threshold

```math
\delta_\Lambda(r)=\min_{v\in\Lambda\setminus\{0\}}
\tau(|v_x|/r,r|v_y|).
\tag{25}
```

On every compact $r$-interval only finitely many vectors can minimize: a fixed nonzero vector gives an upper bound on the minimum, and the corresponding difference bodies confine all possible minimizers to a fixed compact set. Put $r=e^u$. For a vector with both coordinates nonzero, each of its at most two branches in (24) is of the form

```math
a e^{-2u}+d e^u
\quad\text{or}\quad
a e^{-2u}+d e^u+e e^{4u},
```

with positive coefficients; the branch changes at most once. Each expression is strictly convex and meets a fixed level in at most two points. Axis vectors give a positive multiple of $e^u$ or $e^{-2u}$. Consequently a finite minimum of these functions cannot be constant on an open interval, so $\delta_\Lambda$ is not constant there.

Let $d=\operatorname{covol}(\Lambda)$. For $z<\delta_\Lambda(r)$, the translates of $K_z$ have disjoint interiors and

```math
\mu_{g_r\Lambda}([0,z])=\operatorname{area}(K_z)/d.
```

For $z>\delta_\Lambda(r)$, some translates overlap in positive area, so the preceding equality becomes a strict inequality. Choosing $z$ between two distinct overlap thresholds distinguishes the corresponding probability laws. This proves the geometric lemma.

### Nonconvergence for badly approximable $\alpha$

Suppose, for contradiction, that $P_N\Longrightarrow\nu$. Choose a subsequence $N_j$ whose scaled lattices converge to some $\Lambda\in\Omega_\alpha$. For every fixed $r>0$, the integers $N'_j=\lfloor r^3N_j\rfloor$ satisfy

```math
g_{(N'_j)^{1/3}}L_\alpha\longrightarrow g_r\Lambda.
```

Equation (20) forces $\nu_{g_r\Lambda}=\nu$ for every $r>0$. But (19) says

```math
\nu_{g_r\Lambda}=\frac3{r^3}\int_0^r u^2\mu_{g_u\Lambda}\,du.
\tag{26}
```

For any bounded continuous $h$, write $M_h(u)=\int h\thinspace d\mu_{g_u\Lambda}$. This is continuous in $u>0$, by the same finite-minimum argument used above. If the left side of (26) is independent of $r$, differentiation gives

```math
\frac d{dr}\left(r^3\int h\,d\nu\right)=3r^2M_h(r),
```

so $M_h(r)=\int h\thinspace d\nu$ for all $r>0$. Thus $\mu_{g_r\Lambda}$ would be independent of $r$, contrary to the geometric lemma. This contradiction proves the bounded-partial-quotient case of (B1), completing the classification.

## 9. Consequences and limitations

The growth formula distinguishes exponent from uniform big-O. If $\mu(\alpha)=2$, the limsup exponent is $2/3$, but $W(n)=O(n^{2/3})$ holds precisely for bounded partial quotients. Unbounded partial quotients with the same irrationality exponent can produce arbitrarily large normalized excursions, and in fact the mass escape in (B2).

For $\mu=3$, the exponent is $4/5$; for $\mu=4$, it is $6/7$. Liouville parameters have limsup exponent one, while still satisfying $W(n)=o(n)$. The source's bounded subsequences coexist with all of these upper-growth exponents.

The bound (7) is an upper envelope, not a pointwise two-sided approximation by $\inf_k(q_k^2+n/q_k)$. Such a two-sided statement would contradict the bounded subsequences.

This note does not assert a logarithmic-average law for every irrational bet. For quadratic irrationals, the periodic diagonal lattice supplies such a law, along with explicit phase-indexed counting limits. For general bounded-type numbers, logarithmic averaging depends on the time-average behavior of their diagonal lattice orbit. For unbounded-type numbers, mass escape along selected prefixes alone does not determine logarithmically weighted behavior.

No numerical optimization or large computation is needed for these proofs. Optimization remains useful for computing particular phase laws, locating their breakpoints, and generating exact finite certificates for explicit examples.
