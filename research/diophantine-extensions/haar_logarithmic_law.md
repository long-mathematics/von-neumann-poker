# A logarithmic distribution for almost every fixed bet

**Research note, 8 December 2026.** This argument extends the [bounded-type transfer](bounded_type_logarithmic_laws.md) to any subsequence on which the lattice occupation measures have a probability limit. The new step is to estimate ordinary prefixes only near individual limiting lattices. Invariance makes the exceptional lattices negligible. No uniform estimate throughout the cusp is needed.

## Statement

Use two distinct cards dealt without replacement, one fixed bet $b>0$, and no raises. Write $V$ for the value and $V_1$ for the first player's guarantee under a pure-strategy restriction. Set

```math
D=(b+1)(b+4),\qquad \kappa=D/(b+2),\qquad \alpha=b/(b+2),
\qquad Y_n=\frac{n(n-1)(V(n)-V_1(n))}{n^{2/3}}.
```

Let $X$ be the space of unimodular planar lattices with Haar probability $m_X$. Put

```math
L_\alpha=\lbrace (k,\alpha k-p):k,p\in\mathbb Z\rbrace,\quad
g_r=\mathrm{diag}(1/r,r),\quad
\Lambda_R=g_R L_\alpha,\quad a_t=g_{\exp t}.
```

For $\Lambda\in X$ let $\mu_\Lambda$ be the distribution of the minimum of

```math
F_b(x,y)=\frac{b\kappa^2}{D}x^2+
\frac{(b+2)^2}{D}\big(\max(y,0)+b\max(-y,0)\big)
```

on $\Lambda+U$, with $U$ uniform modulo $\Lambda$. Define

```math
\beta_T=\frac1T\int_0^T\delta_{a_t L_\alpha}\,dt,\qquad
H_N=\sum_{n=2}^N\frac1n,\qquad
\mathcal L_N=\frac1{H_N}\sum_{n=2}^N\frac{\delta_{Y_n}}n.
```

**Theorem.** Suppose $T_j\to\infty$ and $\beta_{T_j}$ converges weakly to a probability $\rho$ on $X$. Then

```math
\mathcal L_{\lfloor\exp(3T_j)\rfloor}
\Longrightarrow \int_X\mu_\Lambda\,d\rho(\Lambda).
```

**Corollary.** For Lebesgue-almost every $b>0$, the full logarithmic sequence converges to the law obtained by sampling a Haar lattice and then a uniform translate. The cost still depends on the fixed bet. The ordinary prefixes fail to converge for every irrational bet by the [main theorem](../../papers/diophantine-distributions/poker_diophantine_distribution.tex).

## 1. Ordinary prefixes at a single limiting lattice

Write $P_N=(N-1)^{-1}\sum_{n=2}^N\delta_{Y_n}$ and

```math
\nu_\Lambda=\int_0^1\mu_{g_{u^{1/3}}\Lambda}\,du.
```

Call a lattice resonant if its dual contains a nonzero vertical vector. We claim that if $N_j\to\infty$ and $\Lambda_{N_j^{1/3}}\to\Lambda$ with $\Lambda$ nonresonant, then $P_{N_j}\Rightarrow\nu_\Lambda$.

Fix $0<\epsilon<1$ and restrict to $\epsilon N\le n\le N$, where $N=N_j$. Put $R=N^{1/3}$, $c=n-1/2$, $r=c^{1/3}$ and $s=r/R$. Choose basis matrices $S_j\to S$ for $\Lambda_R\to\Lambda$ using a local section of the lattice quotient. For $e_1=(1,0)^t$, put

```math
z_{n,j}=-\frac{c}{\kappa R}S_j^{-1}e_1\pmod{\mathbb Z^2}.
```

The affine lattice $g_s S_j(\mathbb Z^2+z_{n,j})$ consists exactly of the points

```math
(x,y)=\left(\frac{k-c/\kappa}{r},\,r(\alpha k-p)\right),
\qquad k,p\in\mathbb Z.
```

**Comparison with the finite game.** We use the finite-game cost and localization lemma in section 2 of the [manuscript](../../papers/diophantine-distributions/poker_diophantine_distribution.tex), based on [Kulhia and Kuikanmäki](https://zenodo.org/records/24840890), Theorem 15 and Lemma 27. Here $k$ plays the role of their integer $t$. On bounded coordinate sets, both integers are eventually positive,

```math
p+k=2c/(b+4)+O_b(r),\quad
\sigma=(b+2)y/r,\quad e=-\kappa rx+y/r.
```

Thus $p+k\le n$ and $-(b+2)\le\sigma\le b$. Substituting in the two sign formulas of that lemma gives

```math
\frac{Q(p,k)}{Dr^2}=F_b(x,y)+O_b(r^{-2}).
```

Indeed the cross term in $e^2$ and the terms involving $\sigma e$ are bounded before division, and $c=r^3$. Constants here can depend on the coordinate bound.

The matrices $g_s S_j$ and their inverses range in a compact set for this fixed cutoff. Taking a unit-square representative of the translate supplies a bounded point. Coercivity then bounds every minimizer of $F_b$ uniformly. This gives $Q_n=O(r^2)$ and excludes the no-bet candidate $bc^2$. Conversely, localization gives $|\alpha k-p|=O(Q_n/n)=O(1/r)$ and $|k-c/\kappa|=O(1+\sqrt{Q_n})=O(r)$ at every finite-game minimizer. Both minima therefore use bounded coordinates. The bounded correction between $Q_n/D$ and $n(n-1)(V-V_1)$, together with $r^2/n^{2/3}=1+O(1/n)$, gives

```math
Y_n=\min_{v\in g_sS_j(\mathbb Z^2+z_{n,j})} F_b(v)+O(r^{-2})
```

uniformly on the truncated interval.

**Averaging the translates.** For bounded continuous $h$, the function

```math
(B,s,z)\longmapsto h\left(\min_{m\in\mathbb Z^2}F_b(g_sB(m+z))\right)
```

is continuous on invertible matrices, positive scales and the two-torus. Locally only finitely many $m$ can minimize, by the bounded-point argument and a bound on the inverse matrices. In particular $\Lambda\mapsto\mu_\Lambda(h)$ is continuous in lattice charts, and so is $\nu_\Lambda(h)$ by dominated convergence.

For a fixed nonzero integer frequency $\ell$, the first coordinate $w_j$ of $S_j^{-t}\ell$ has a nonzero limit by nonresonance. The phases $\ell\cdot z_{n,j}$ have successive difference $-w_j/(\kappa R)$ modulo one. For large $j$ its distance from the nearest integer is comparable to $1/R$. The geometric sum of the corresponding exponentials on any interval is therefore $O_{\ell,b,\Lambda}(R)=o(N)$.

By uniform continuity we may replace $S_j$ by $S$ and $s$ by $(n/N)^{1/3}$ with vanishing error. Partition $[\epsilon,1]$ into finitely many short intervals, freeze the scale on each, and approximate each resulting torus function uniformly by a trigonometric polynomial. The nonconstant modes vanish after division by $N$. The constant terms give the integrals over uniform translates. Letting the approximation error and mesh tend to zero gives the integral defining $\nu_\Lambda(h)$ restricted to $[\epsilon,1]$. The omitted contributions to each side have absolute value at most $(\epsilon+o(1))\Vert h\Vert_\infty$. This proves the claim by sending $\epsilon$ to zero.

## 2. Why the exceptions cost no logarithmic mass

The probability $\rho$ is invariant under every $a_v$, since shifting the averaging interval by fixed $v$ costs at most $2|v|\Vert h_0\Vert_\infty/T$ for any bounded continuous test $h_0$ on $X$.

On the resonant set, let $d(\Lambda)$ be the shortest positive vertical dual length. This exists by discreteness and is measurable by testing the countably many nonzero integer vectors in local dual bases. Under $a_v$ the dual transforms by $a_v^{-t}$, so the length is multiplied by $e^{-v}$. The sets where $e^k\le d(\Lambda)< e^{k+1}$, $k\in\mathbb Z$, are disjoint translates of each other. Invariance and finiteness force each to have measure zero. Their union is the entire resonant set.

For fixed bounded continuous $h$, put $N(t)=\lfloor e^{3t}\rfloor$, set $P_1(h)=0$, and define

```math
E(t)=\left|P_{N(t)}(h)-\nu_{a_tL_\alpha}(h)\right|.
```

Whenever $t_i\to\infty$ and $a_{t_i}L_\alpha$ converges to a nonresonant lattice, $E(t_i)\to0$ by section 1 and continuity, since $N(t_i)^{1/3}/e^{t_i}\to1$.

For $\delta>0$ and integer $m\ge1$, let $U_m$ be the complement in $X$ of the closure of

```math
\lbrace a_t L_\alpha:t\ge m,\ E(t)\ge\delta\rbrace.
```

These open sets increase and their union contains every nonresonant lattice. Otherwise one could choose bad visits at times at least $m$ within distance $1/m$ of that lattice in a compatible metric. By the open-set inequality for weak convergence,

```math
\liminf_j\beta_{T_j}(U_m)\ge\rho(U_m),\qquad
\lim_{m\to\infty}\rho(U_m)=1.
```

The fraction of bad times is at most $m/T_j+1-\beta_{T_j}(U_m)$. First send $j$ and then $m$ to infinity. Since $E\le2\Vert h\Vert_\infty$ and $\delta$ was arbitrary, the average error tends to zero. Hence

```math
\frac1{T_j}\int_0^{T_j}P_{N(t)}(h)\,dt
\longrightarrow\int_X\nu_\Lambda(h)\,d\rho(\Lambda)
=\int_X\mu_\Lambda(h)\,d\rho(\Lambda).
```

The equality uses Fubini and invariance under $g_{u^{1/3}}$ for each $u>0$.

## 3. Recovering the logarithmic weights

For $N=N(T)\ge2$, integration over the steps gives

```math
3\int_0^T P_{N(t)}(h)\,dt
=\sum_{n=2}^{N-1}\log(1+1/n)P_n(h)+O(\Vert h\Vert_\infty/N).
```

Summation by parts gives the exact identity

```math
\sum_{n=2}^N\frac{h(Y_n)}n
=\frac{N-1}N P_N(h)
+\sum_{n=2}^{N-1}\frac{n-1}{n(n+1)}P_n(h).
```

The coefficients in the two sums differ by $O(n^{-2})$. The total discrepancy is bounded independently of $T$, and $H_N=3T+O(1)$. This proves the theorem.

## 4. Almost every bet

Use the expanding-horosphere genericity statement in Kleinbock, Shi and Weiss, [*Pointwise equidistribution with an error rate and with respect to unbounded functions*](https://arxiv.org/pdf/1505.06717#page=2), page 2, immediately after (1.3). For the flow $a_t$ on $`X=\mathrm{SL}_2(\mathbb R)/\mathrm{SL}_2(\mathbb Z)`$ the expanding group consists of lower shears $U_\alpha$ with lower-left entry $\alpha$. Indeed $a_{-t}U_\alpha a_t=U_{\exp(-2t)\alpha}$ and $U_\alpha\mathbb Z^2=L_\alpha$. Haar measure on this group is Lebesgue measure in $\alpha$.

Taking the base point $\mathbb Z^2$ gives convergence against all continuous compactly supported tests for almost every $\alpha$. The limiting Haar measure has mass one, so compactly supported cutoffs of arbitrarily large Haar integral give tightness and weak probability convergence. The inverse change $b=2\alpha/(1-\alpha)$ is locally Lipschitz on $(0,1)$ and preserves null sets. Apply the theorem with $T=(\log N)/3$ for every integer $N$.

Each local law is atomless because a level of the minimum in a fundamental domain lies in finitely many translates of a planar level curve of area zero. Hence the mixture is atomless too, and the logarithmic CDF converges at every threshold. This argument gives neither a rate nor convergence of unbounded moments. The [cusp theorem](cusp_loss.md) treats occupation limits that lose mass. The [exceptional bounded-type example](bounded_type_logarithmic_laws.md) gives nonconvergence without escape.
