# Independent audit: sharp Diophantine growth

Date: 5 December 2026.

## Verdict

The growth argument is complete. I checked its finite-game inputs directly against Theorem 15 and Lemma 27 of the supplied source PDF (printed pp. 17–18 and 33–35), including the direction of the bounded correction, the admissible strip, and the source's bounded-loss subsequence. I found no substantive gap in the claimed exponent or uniform power-bound criterion. The details below make the quantifiers and two occasionally implicit admissibility steps explicit.

The audit does not establish publication priority or constitute a proof-assistant formalization. No numerical evidence is used in the proof.

## 1. Input and low-loss localization

Fix an irrational bet $b>0$, and write

```math
\alpha=\frac b{b+2},\quad D=(b+1)(b+4),\quad
\kappa=\frac D{b+2},\quad c=n-\frac12,\quad t_0=c/\kappa.
```

For an admissible integer pair $(p,t)$, put

```math
\delta=\alpha t-p,\quad \sigma=(b+2)\delta,\quad
m=p+(b+2)t=\kappa t-\delta,\quad e=c-m.
```

The admissibility conditions are

```math
p,t\ge1,\qquad p+t\le n,\qquad -(b+2)\le\sigma\le b.
```

Let $Q_n$ be the minimum of $bc^2$ and $Q(p,t)=bc^2-DE(p,t)$ over those pairs. The source gives

```math
\frac{Q_n}{D}-\Delta_b\le W_1(n)\le\frac{Q_n}{D}
\quad(n>2+b/2),\qquad
\Delta_b=\frac{bD}{4(b+2)^2}+\frac14.
```

Its two lower bounds imply that whenever $Q_n< bc^2/4$, a minimizing admissible pair exists and

```math
|\delta|\le C_bQ_n/n,\qquad
|e|\le C_b(1+\sqrt{Q_n}),\qquad
|t-t_0|\le C_b(1+\sqrt{Q_n}).\tag{1}
```

Here $c-1=n-3/2\ge n/4$ for $n\ge2$, and the final estimate uses $t-t_0=(\delta-e)/\kappa$ and $|\delta|\le1$ on the admissible strip. The no-bet candidate has cost $bc^2$, so it cannot minimize under the stated low-cost hypothesis.

The source's upper bound is

```math
Q(p,t)\le b(|e|+(b+2)/2)^2
+(b+1)(b+2)|\sigma|(c+|e|+1).\tag{2}
```

## 2. Uniform convergent-block upper bound

Let $p_k/q_k$ be the convergents of $\alpha$. There are constants $q_0(b)$ and $C_b>0$ such that, for every convergent denominator $q=q_k\ge q_0(b)$ and every $n\ge C_bq$,

```math
W_1(n)\le C_b(q^2+n/q).\tag{3}
```

**Proof.** In any block $t=a,a+1,\ldots,a+q-1$, the points $\alpha t$ lie within $1/q_{k+1}$ of the translated grid $a\alpha+ip_k/q$. Thus some $t$ satisfies

```math
\|\alpha t\|\le\frac1{2q}+\frac1{q_{k+1}}\le\frac3{2q}.
```

Take the block ending at $\lfloor t_0\rfloor$ and let $p$ be nearest to $\alpha t$. Then $t\le t_0$, $t>t_0-q$, $|\delta|\le3/(2q)$ and $|e|\le\kappa q+1/2$.

For explicit admissibility, it suffices to take $q\ge\lceil2/\alpha\rceil$ and $n\ge4\kappa q$. Then $t\ge q\ge1$, $p\ge1$, and $|\delta|\le\alpha$ ensures the entire admissible strip. Also

```math
p+t\le(1+\alpha)t_0+\frac12
=\frac{2c}{b+4}+\frac12< n.
```

Substitute into (2); the remaining constant term is absorbed into $q^2$. This proves (3) with constants depending only on the fixed bet. $\square$

Fixing any sufficiently large $q_k$ in (3), dividing by $n$, and then letting $n\to\infty$ gives

```math
\limsup_{n\to\infty}\frac{W_1(n)}n\le C_b/q_k.
```

Letting $k\to\infty$ proves $W_1(n)=o(n)$ for every irrational bet.

## 3. Uniform large excursions

For consecutive denominators $q=q_k$, $q'=q_{k+1}$, let

```math
\delta_k=q\alpha-p_k,\qquad N_k=q(q')^2.
```

The standard convergent estimates give

```math
\frac1{q+q'}<|\delta_k|<\frac1{q'}.
```

For every integer pair $(p,t)$,

```math
q(\alpha t-p)-\delta_k(t-t_0)
=p_kt-qp+\delta_kt_0.
```

Taking distance to the integers and applying (1), if $Q_n< bc^2/4$,

```math
d_n:=\|\delta_kt_0\|
\le C_b\left(\frac{qQ_n}{n}+\frac{1+\sqrt{Q_n}}{q'}\right).\tag{4}
```

For $N_k\le n\le2N_k$, the condition $d_n\ge1/4$ forces $Q_n\ge c_b(q')^2$. Indeed, if $Q_n<\varepsilon(q')^2$, the right side of (4) is at most $C_b(\varepsilon+\sqrt\varepsilon+1/q')$, which is less than $1/4$ when $\varepsilon$ is fixed sufficiently small and $k$ sufficiently large. The alternative $Q_n\ge bc^2/4$ already implies the required lower bound since $N_k^2/(q')^2=q^2(q')^2\to\infty$. The bounded correction between $W_1$ and $Q_n/D$ can then be absorbed. Consequently

```math
W_1(n)\ge c_b(q')^2
\quad(N_k\le n\le2N_k,\ d_n\ge1/4).\tag{5}
```

For every $n$ in the same interval, (3), applied to denominator $q'$, gives

```math
W_1(n)\le C_b(q')^2.\tag{6}
```

This application is admissible for all large $k$, since $N_k/q'=qq'\to\infty$.

### Exact phase-counting estimate

For $0< s<1/2$, any interval $J$ on the circle, and an interval of $L$ consecutive integers,

```math
\#\{n:\{sn+\theta\}\in J\}
=|J|L+O(Ls+s^{-1}+1),\tag{7}
```

uniformly in the initial phase, interval endpoints, and starting integer. Compare the sum with the integral of the periodic indicator over the same interval. The sum–integral difference is bounded by the number of crossings of the two boundary points, $O(Ls+1)$; complete rotations give the integral $|J|L+O(s^{-1})$. Negative slopes are handled by reflection. Closed endpoints change at most the same boundary-crossing error.

Here $s=|\delta_k|/\kappa\asymp_b1/q'$, while $L\asymp N_k$. The relative error is $O_b(1/q'+q'/N_k)=o(1)$. Thus the phase condition in (5) holds for a set of

```math
\left(\frac12+o(1)\right)N_k
```

integers in $[N_k,2N_k]$. Statements (5) and (6) prove the claimed uniform excursion theorem.

## 4. The complete uniform power-bound criterion

For $2/3\le\gamma<1$, put $a=\gamma/[2(1-\gamma)]\ge1$. Then

```math
W_1(n)=O(n^\gamma)
\iff q_{k+1}=O(q_k^a)
\iff \inf_{q\ge1}q^a\|q\alpha\|>0.\tag{8}
```

Necessity follows from (5): $q'^2\ll(qq'^2)^\gamma$, and rearrangement gives $q'\ll q^a$.

For sufficiency, choose the first denominator $q'$ above $n^{1-\gamma}$ and let $q$ be its predecessor. If $q'\le Kq^a$, then

```math
n^{1-\gamma}< q'\le K n^{a(1-\gamma)}=K n^{\gamma/2}.
```

For large $n$, (3) applies at $q'$ and gives $W_1(n)\ll n^\gamma$.

For the last equivalence, a positive lower bound at convergents yields $q'\ll q^a$ by $\Vert q_k\alpha\Vert <1/q_{k+1}$. Conversely, if $q_k\le q< q_{k+1}$, the best-approximation property gives

```math
\|q\alpha\|\ge\|q_k\alpha\|
>\frac1{q_k+q_{k+1}}
\ge\frac1{(1+K)q_k^a}.
```

Multiplication by $q^a$ gives a fixed positive bound. Finitely many initial denominators can be incorporated because $\alpha$ is irrational.

For completeness, **no irrational bet has $W_1(n)=O(n^\gamma)$ when $\gamma<2/3$**. At the excursion scale,

```math
\frac{q'^2}{(qq'^2)^{2/3}}=(q'/q)^{2/3}\ge1,
```

and (5) holds for infinitely many $n$. Thus (8), together with this exclusion, really classifies every uniform sublinear power bound.

## 5. Exact logarithmic growth exponent

Let

```math
\omega=\limsup_k\frac{\log q_{k+1}}{\log q_k}\in[1,\infty].
```

For any $\tau>\omega$ when $\omega<\infty$, eventually $q'\le q^\tau$. Choosing the first denominator above $n^{1/(2\tau+1)}$ in (3) gives

```math
W_1(n)\ll_{b,\tau}n^{2\tau/(2\tau+1)}.
```

Let $\tau\downarrow\omega$. If $\omega=\infty$, sublinearity supplies the upper exponent $1$.

For the lower bound, choose $n_k\in[N_k,2N_k]$ satisfying (5), along convergents approaching the defining limsup. Then

```math
\frac{\log(1+W_1(n_k))}{\log n_k}
\ge\frac{2\log q_{k+1}+O_b(1)}{\log q_k+2\log q_{k+1}+O(1)}.
```

This yields

```math
\limsup_{n\to\infty}\frac{\log(1+W_1(n))}{\log n}
=\frac{2\omega}{1+2\omega}.
```

The identity $\mu(\alpha)=1+\omega$ follows from the two-sided convergent error estimates and Legendre's criterion. This gives the exponent $2(\mu-1)/(2\mu-1)$, with value $1$ at $\mu=\infty$.

The source's Theorem 16(d) supplies infinitely many $n$ with $W_1(n)< b+3$, so the corresponding logarithmic liminf is $0$.

## 6. Optional simplification: state the exponent directly in terms of the bet

The irrationality exponents of $b$ and $\alpha=b/(b+2)$ agree. Indeed, a reduced approximation $p/q\to b$ corresponds to

```math
\frac p{p+2q}\longrightarrow\frac b{b+2}.
```

The reduction factor divides $2$, the new denominator is comparable to $q$, and the new approximation error is comparable to the old error. Conversely use $2p/(q-p)$ for approximations to $\alpha$. Multiplicative constants do not change irrationality exponents. Thus the final formula may be written with $\mu(b)$ itself.

## Presentation cautions

- Use different symbols for a trial exponent $\tau>\omega$ and the desired power exponent $\gamma$.
- State excursion assertions for all sufficiently large convergent indices; the asymptotic half-count is a statement as $k\to\infty$.
- The convergent upper envelope is not a pointwise two-sided asymptotic, since bounded-loss subsequences persist.
- “Upper growth exponent” must mean the logarithmic limsup, not a limit or an everywhere lower bound.
