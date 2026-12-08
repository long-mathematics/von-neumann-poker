# Independent audit: source reduction and escape for unbounded partial quotients

Date: 5 December 2026.

## Verdict

The source-to-cost reduction, affine-lattice approximation, and unbounded-partial-quotient escape theorem are correct. I found no substantive gap. The ordinary-distribution classification must be stated for weak convergence to a probability measure on the finite half-line $[0,\infty)$ and for uniform counting over deck sizes. It is not a statement about logarithmic averaging or the compactification obtained by adjoining infinity.

I independently checked the formulas against Kulhia--Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker*, PDF pages 17--18 and 33--35. In particular, the negative-error formula below was rederived from the stated guarantee $E(p,t)$, rather than inferred from the PDF's flattened fraction typography.

## 1. Exact source interface

Let $b>0$, $D=(b+1)(b+4)$, $\alpha=b/(b+2)$, $\kappa=D/(b+2)$, and $c=n-1/2$. The source defines

```math
W(n)=n(n-1)(V(n)-V_1(n))\ge0.
```

Here $V_1$ is the best guarantee available to the first player without randomization; the second player remains unrestricted. The normalization is over the $n(n-1)$ ordered distinct-card deals.

Theorem 15 states

```math
n(n-1)V_1(n)=\max\left(0,\max_{(p,t)\in\mathcal{A}_n}E(p,t)\right),
```

where

```math
\mathcal{A}_n=\{(p,t)\in\mathbb{Z}^2:p,t\ge1,\ p+t\le n,\ -(b+2)\le\sigma\le b\},
```

```math
\sigma=bt-(b+2)p,
\qquad E(p,t)=p(2n-1-p)-(b+2)pt-\sigma_-(n-p-t).
```

Set $m=p+(b+2)t$, $e=c-m$, and $Q(p,t)=bc^2-DE(p,t)$. Lemma 27 gives

```math
Q_n=\min\bigl(bc^2,\min_{\mathcal{A}_n}Q(p,t)\bigr),
```

```math
Q_n/D-\Delta_b\le W(n)\le Q_n/D\quad(n>2+b/2),
\qquad \Delta_b=\frac{bD}{4(b+2)^2}+\frac14.
```

The upper inequality holds for every $n\ge2$. Thus the mixed-strategy correction is bounded uniformly in $n$ and has the direction needed in the escape proof: a small value of $W$ forces a small value of $Q_n$.

For $\sigma\ge0$,

```math
Q=be^2+(b+2)\sigma(c+e).
```

For $\sigma=-s\le0$, direct expansion gives

```math
Q=be^2+bse+b(b+2)sc+\frac D2s-(b+1)s^2.
```

This is equivalent to the source's completed-square form

```math
Q=b(e+s/2)^2+s\left(b(b+2)c+D/2-(5b/4+1)s\right).
```

No sign or factor of two is missing in the prior note.

## 2. Localization needed for the determinant obstruction

Write

```math
\delta=\alpha t-p=\frac\sigma{b+2},\qquad t_0=\frac c\kappa.
```

The exact identities are

```math
m=\kappa t-\delta,
\qquad e=-\kappa(t-t_0)+\delta.
```

The strip gives $-1\le\delta\le\alpha<1$. Put $\varpi_b=(b+2)\min(b,1/2)>0$. Lemma 27(b) gives

```math
Q\ge\min\{bc^2/4,\ \varpi_b|\sigma|(c-1)\},
```

```math
Q\ge\min\{bc^2/4,\ b((|e|-(b+2)/2)^+)^2\}.
```

Consequently, whenever $Q_n< bc^2/4$, the no-bet candidate cannot attain $Q_n$, and an admissible minimizing pair exists. At every such pair, for all large $n$,

```math
|\delta|\le C_bQ_n/n,\qquad
|e|\le C_b(1+\sqrt{Q_n}),\qquad
|t-t_0|\le C_b(1+\sqrt{Q_n}).
```

The last inequality uses the exact identity above and the bounded strip; it does not rely on any Diophantine lower bound.

## 3. Determinant identity: signs and scale checked

Let $p_k/q_k$ be a continued-fraction convergent of the irrational $\alpha$, and abbreviate

```math
q=q_k,\qquad q'=q_{k+1},\qquad \delta_k=q\alpha-p_k.
```

The usual convergent estimates give

```math
\frac1{q+q'}<|\delta_k|<\frac1{q'}.
```

For every integer pair $(p,t)$,

```math
q(\alpha t-p)-\delta_k(t-t_0)
=p_kt-qp+\delta_kt_0.
```

Since $p_kt-qp$ is an integer,

```math
d_n:=\|\delta_kt_0\|
\le q|\delta|+|\delta_k|\,|t-t_0|.
```

At a low-cost minimizer this becomes

```math
d_n\le C_b\left(\frac{qQ_n}{n}+
\frac{1+\sqrt{Q_n}}{q'}\right).\tag{1}
```

This obstruction is valid regardless of the sign of the convergent error. No assumption that $\delta_k/\kappa$ is irrational is needed.

## 4. Uniform counting lemma, including rational slopes and shrinking intervals

Let $0< s<1/2$, let $I$ be $L$ consecutive integers, and let $J$ be an interval on $\mathbb{R}/\mathbb{Z}$. Uniformly in the initial phase and in the endpoints of $J$,

```math
\#\{n\in I:\{sn+\theta\}\in J\}
=|J|L+O(Ls+s^{-1}+1).\tag{2}
```

A complete proof can be given without invoking an equidistribution theorem. Let $f(x)=1_J(\lbrace sx+\theta\rbrace )$. Compare the integer sample on each unit interval with its integral there. A discrepancy can occur only if that interval meets a jump of $f$. Over $L$ units there are at most $2Ls+O(1)$ jumps, and each contributes at most one. Thus the sum differs from the integral by $O(Ls+1)$. The integral consists of full periods of length $1/s$, whose mean is $|J|$, and at most two partial periods. The latter contribute an error $O(1/s)$. This proves (2).

Closed versus open endpoints change the bound by at most the same jump count. A circle interval crossing zero can be treated as two intervals. Negative slopes are treated by reversing the direction. In particular, (2) holds for rational slopes and for intervals whose widths tend to zero along the sequence.

In the application,

```math
\delta_kt_0=\frac{\delta_k}{\kappa}(n-1/2),
\qquad s=|\delta_k|/\kappa\asymp_b1/q'.
```

At $N=q(q')^2$, the normalized discrepancy for an interval of $O(N)$ integers is

```math
O_b\left(\frac1{q'}+\frac{q'}N\right)
=O_b\left(\frac1{q'}+\frac1{qq'}\right)=o(1).
```

This is uniform in the shrinking target interval needed below.

## 5. Escape of the complete prefix mass

Assume $r=q'/q\to\infty$ along a convergent subsequence, and put $N=q(q')^2$. Fix $M\ge0$ and $0<\eta<1$. For $\eta N\le n\le N$, if $Y_n=W(n)/n^{2/3}\le M$, the bounded correction gives

```math
Q_n\le D(Mn^{2/3}+\Delta_b).
```

For all sufficiently large convergents this is uniformly below $bc^2/4$, so (1) applies. Substitution gives

```math
d_n\le C_b\left(
M\eta^{-1/3}r^{-2/3}
+\sqrt M\,r^{-1/3}
+\frac1{\eta(q')^2}+\frac1{q'}
\right).\tag{3}
```

Every term tends to zero for fixed $b,M,\eta$. Therefore all such low-loss integers fall in a shrinking circle neighborhood of zero. Formula (2) counts only $o(N)$ of them in $[\eta N,N]$. The earlier deck sizes number at most $\eta N+O(1)$, so

```math
\limsup_kP_{N_k}([0,M])\le\eta.
```

Letting $\eta\downarrow0$ proves

```math
\boxed{P_{N_k}([0,M])\longrightarrow0
\quad\text{for every fixed }M<\infty.}
```

The same argument includes $M=0$; the bounded correction was retained throughout. It shows that the empirical laws are not tight on $[0,\infty)$ and cannot converge weakly to a probability measure there.

### Quantitative version with a natural cutoff

An especially clean cutoff, suggested in the coordinating audit and independently checked here, is

```math
n_0=q^2q',\qquad N=qq'^2.
```

For $n_0\le n\le N$,

```math
q n^{-1/3}\le(q/q')^{1/3},\qquad
\frac{n^{1/3}}{q'}\le(q/q')^{1/3},\qquad
\frac qn\le\frac1{qq'}\le\frac1{q'}.
```

Since $n_0\to\infty$, low-cost localization is uniform on this interval. Substituting $Q_n\le D(Mn^{2/3}+\Delta_b)$ directly in (1) shows that $Y_n\le M$ requires

```math
d_n\le C_{b,M}\bigl((q/q')^{1/3}+1/q'\bigr).
```

The phase-counting error divided by $N$ is $O_b(1/q'+q'/N)=O_b(1/q')$. The discarded prefix has mass at most $n_0/N+O(1/N)=q/q'+O(1/N)$, which is also absorbed. Consequently

```math
\boxed{
P_{q_kq_{k+1}^2}([0,M])
\le C_{b,M}\left[
\left(\frac{q_k}{q_{k+1}}\right)^{1/3}
+\frac1{q_{k+1}}\right]
}
```

for all sufficiently large indices. This proves the qualitative escape theorem immediately along every subsequence with $q_{k+1}/q_k\to\infty$.

## 6. Audit of the affine-lattice reduction

This subsection checks the passage from the finite game to the lattice functional. Compactness and the moving-basis Fourier argument are being independently audited elsewhere.

Let $R=c^{1/3}$ and

```math
X=(t-t_0)/R,\qquad Y=R(\alpha t-p).
```

Then

```math
e=-\kappa RX+Y/R,\qquad \sigma=(b+2)Y/R.
```

Substitution in the exact positive- and negative-error identities in Section 1 yields

```math
\frac{Q(p,t)}{DR^2}
=F_b(X,Y)+O_b(R^{-2})
```

uniformly for $(X,Y)$ in a fixed bounded set, where

```math
F_b(X,Y)=\frac{bD}{(b+2)^2}X^2
+\frac{(b+2)^2}{D}(Y_++bY_-).
```

In the positive branch the largest error term is a constant times $XY/R^2$; in the negative branch it has the same order, while the linear $sD/2$ term contributes $O(R^{-3})$. Thus the stated $O(R^{-2})$ rate is correct in both branches.

When the scaled lattices have bounded bases, every affine translate has a point in a uniformly bounded fundamental parallelogram. Such a point corresponds to

```math
t=c/\kappa+O_b(R),\quad
p=\alpha c/\kappa+O_b(R),\quad
p+t=2c/(b+4)+O_b(R),\quad
\sigma=O_b(R^{-1}).
```

Because $b>0$ is fixed and $R=o(c)$, these pairs are admissible for all sufficiently large $n$. They yield $Q_n=O_b(R^2)$. The source localization then confines all finite-game minimizers to bounded $X,Y$. Conversely, coercivity of $F_b$ confines the lattice minimizers to a bounded set, and these too are eventually admissible. Hence the two minima may be compared uniformly.

Finally, $W=Q_n/D+O_b(1)$ contributes $O_b(R^{-2})$ after scaling. Replacing $c^{2/3}$ by $n^{2/3}$ contributes only $O_b(n^{-1})$, since the normalized minima are bounded. This proves

```math
\boxed{
\frac{W(n)}{n^{2/3}}
=\min_{v\in g_RL_\alpha-(c/(\kappa R),0)}F_b(v)
+O_b(n^{-2/3}).
}
```

There is no missing feasibility condition or unbounded correction term in this reduction.

## 7. Scope conclusion

The source proves bounded loss for rational $b$, hence convergence to $\delta_0$. The escape theorem above excludes ordinary weak probability convergence for every irrational $b$ whose $\alpha=b/(b+2)$ has unbounded partial quotients. Combined with the separate bounded-type nonconvergence proof, this yields the complete positive-bet rational--irrational dichotomy.

The argument does not prove pointwise divergence of $Y_n$, a single asymptotic power law, or a logarithmic-average law for all irrational bets. None of those stronger assertions is needed for the stated results.
