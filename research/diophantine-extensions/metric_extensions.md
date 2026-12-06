# Logarithmic growth bounds and the Hausdorff spectrum

These refinements follow from the upper bounds and excursion estimates in [Diophantine growth and empirical distributions of pure-strategy loss in finite poker](../../papers/diophantine-distributions/poker_diophantine_distribution.pdf) ([LaTeX source](../../papers/diophantine-distributions/poker_diophantine_distribution.tex)). They give an exact logarithmic bound criterion, an almost-everywhere critical envelope, and the Hausdorff spectrum of the growth exponent. The finite-game input comes from Kulhia and Kuikanmäki, Theorem 15 and Lemma 27 ([source paper](https://zenodo.org/records/24840890)). The classical metric approximation theorems used below are attributed separately.

## Inputs and notation

Fix an irrational bet $b>0$, put

```math
\alpha=\frac b{b+2},\qquad
W_b(n)=n(n-1)(V(n)-V_1(n)),\qquad
Y_n=\frac{W_b(n)}{n^{2/3}},
```

and let $p_k/q_k$ be the continued-fraction convergents of $\alpha$. Write $\Vert x\Vert=\operatorname{dist}(x,\mathbb Z)$ for distance to the nearest integer.

The main manuscript's convergent-block bound and uniform excursion-scale lemmas prove the following two estimates, with constants depending only on fixed $b$:

1. For all sufficiently large convergent denominators $q$ and $n\ge C_b q$,

   ```math
   W_b(n)\ll_b q^2+n/q.
   \tag{U}
   ```

2. For adjacent denominators $q=q_k$, $q'=q_{k+1}$, and $N=qq'^2$, there are integers $n$ in $[N,2N]$ satisfying

   ```math
   W_b(n)\gg_b q'^2.
   \tag{E}
   ```

   In fact a fixed positive proportion of this interval satisfies the lower bound, but that additional strength is unnecessary below.

Also, the main manuscript proves

```math
G(b):=\limsup_{n\to\infty}
\frac{\log(1+W_b(n))}{\log n}
=\frac{2(\mu(b)-1)}{2\mu(b)-1},
\tag{G}
```

Here $\mu(b)$ is the irrationality exponent, and the fraction is interpreted as $1$ when $\mu(b)=\infty$.

## 1. Exact uniform logarithmic bound criterion

**Theorem 1.** For every fixed irrational $b>0$ and every $\eta\ge 0$, the following are equivalent:

```math
W_b(n)=O_{b,\eta}\!\left(n^{2/3}(\log n)^\eta\right),
\tag{1.1}
```

```math
q_{k+1}=O_{b,\eta}\!\left(q_k(\log q_k)^{3\eta/2}\right),
\tag{1.2}
```

```math
\inf_{m\ge2}m(\log m)^{3\eta/2}\Vert m\alpha\Vert >0.
\tag{1.3}
```

The implied constants may depend on $b$ and the fixed exponent $\eta$. No estimate (1.1) is possible with $\eta<0$ for any irrational bet.

**Proof.** First extract from (U) a bound useful at every large $n$. Choose consecutive denominators with

```math
q\le n^{1/3}<q'.
```

The estimate using $q$ gives $W_b(n)\ll_b n/q$. If $q'^2<n/q$, then $q'<\sqrt n$, so the upper estimate using $q'$ is admissible for all sufficiently large $n$; it gives $W_b(n)\ll_b q'^2$, since $n/q'<q'^2$. If $q'^2\ge n/q$, the first bound already controls the smaller expression. Hence, uniformly for large $n$,

```math
W_b(n)\ll_b\min\lbrace n/q,q'^2\rbrace .
\tag{1.4}
```

Assume (1.2), and set $s=3 \eta/2$. Then $q'^2\ll q^2(\log n)^{2s}$. Using $\min(a,b)\le a^{2/3}b^{1/3}$ in (1.4) gives

```math
W_b(n)\ll_b
\left(\frac nq\right)^{2/3}
\left(q^2(\log n)^{2s}\right)^{1/3}
=n^{2/3}(\log n)^{2s/3},
```

which is (1.1).

Conversely, assume (1.1) and use (E) at some $n\in [N,2N]$, $N=qq'^2$. Writing $r=q'/q\ge 1$ gives

```math
r^{2/3}\ll_b\bigl(\log(2q^3r^2)\bigr)^\eta,
\quad\text{and hence}\quad
r\ll_b\bigl(\log2+3\log q+2\log r\bigr)^s.
\tag{1.5}
```

If $s=0$, this says that $r$ is bounded. If $s>0$ and $\log r>\log q$ for arbitrarily large $q$, then (1.5) would imply $r\ll_b(6\log r)^s$ for arbitrarily large $r$, which is impossible. Thus eventually $r\le q$, and substituting into (1.5) gives $r\ll_b(\log q)^s$. This is (1.2).

For the equivalence with (1.3), use the standard bounds

```math
\frac1{q_k+q_{k+1}}<\Vert q_k\alpha\Vert <\frac1{q_{k+1}}
```

and the best-approximation property

```math
q_k\le m<q_{k+1}\ \Longrightarrow\quad
\Vert m\alpha\Vert \ge\Vert q_k\alpha\Vert .
```

The function $m(\log m)^s$ is increasing for $m\ge 2$. Thus a positive lower bound at convergent denominators extends to every denominator, while a lower bound at every denominator and the upper convergent error estimate imply (1.2). Finitely many small denominators do not affect positivity because $\alpha$ is irrational.

Finally, (E) gives, along infinitely many $n\in [qq'^2,2qq'^2]$,

```math
Y_n\gg_b(q'/q)^{2/3}\ge c_b>0.
```

Therefore $Y_n=O((\log n)^\eta)$ with $\eta<0$ is impossible. $\square$

### Exact second-order exponent

The criterion gives the following further exact identity, with $+\infty$ allowed:

```math
\boxed{
\limsup_{n\to\infty}
\frac{\log(1+Y_n)}{\log\log n}
=\frac23\limsup_{k\to\infty}
\frac{\log(q_{k+1}/q_k)}{\log\log q_k}.
}
\tag{1.6}
```

Indeed, each side is the infimum of exponents giving an eventual power bound in its respective logarithm variable; (1.1)–(1.2) identify the two sets of admissible exponents after multiplication by $2/3$. The use of $1+Y_n$ removes any issue at zero. Neither side records the possibly finer question of whether a bound holds at the critical exponent itself; (1.1)–(1.3) do record that question.

## 2. Almost-everywhere critical logarithmic envelope

**Corollary 2.** There is a full-Lebesgue-measure set of $b>0$ such that, simultaneously for every real $\eta$,

```math
\boxed{
W_b(n)=O_{b,\eta}\!\left(n^{2/3}(\log n)^\eta\right)
\quad\Longleftrightarrow\quad \eta>\frac23.
}
\tag{2.1}
```

In particular, for almost every positive bet,

```math
\limsup_{n\to\infty}
\frac{W_b(n)}{n^{2/3}(\log n)^{2/3}}=+\infty,
\tag{2.2}
```

and

```math
\boxed{
\limsup_{n\to\infty}
\frac{\log(1+W_b(n)/n^{2/3})}{\log\log n}
=\frac23.
}
\tag{2.3}
```

**Proof.** Let $s\ge 0$. Apply [Khintchine's theorem](#references), in the conventions of Beresnevich–Dickinson–Velani, §1.1, to

```math
\left|\alpha-\frac pq\right|
<\frac{c}{q^2(\log q)^s},\qquad q\ge2.
```

The approximating function is decreasing, and the relevant series is

```math
\sum_{q\ge2}\frac{c}{q(\log q)^s}.
```

It converges exactly when $s>1$. In that case, for almost every $\alpha$, only finitely many inequalities with $c=1$ hold. Since no fixed denominator gives zero error for an irrational $\alpha$, this implies

```math
\inf_{q\ge2}q(\log q)^s\Vert q\alpha\Vert >0.
```

If $s\le 1$, apply the divergent case for each $c=1/j$, $j\in\mathbb N$, and take their countable intersection. This gives

```math
\inf_{q\ge2}q(\log q)^s\Vert q\alpha\Vert =0
```

almost everywhere. Theorem 1 now gives (2.1) for each fixed exponent. A countable intersection over rational exponents above $2/3$, together with the endpoint $\eta=2/3$ and monotonicity in $\eta$, gives the simultaneous statement for all real exponents. The map $b\mapsto b/(b+2)$ and its inverse preserve null sets on each compact subinterval, so the result transfers from $\alpha$ to $b$. Statements (2.2) and (2.3) follow directly.

**Scope.** This is an upper-envelope statement. It is not a pointwise asymptotic and does not give a lower bound for every large $n$. The bounded-loss subsequence from the main manuscript remains present. It also does not assert an ordinary or logarithmic empirical distribution for almost every bet.

## 3. Exact Hausdorff spectrum of the poker growth exponent

**Corollary 3.** Let $I$ be any nonempty open interval contained in $(0,\infty)$. For $2/3\le \gamma<1$,

```math
\boxed{
\dim_H\lbrace b\in I\setminus\mathbb Q:G(b)=\gamma\rbrace
=\frac{4(1-\gamma)}{2-\gamma}.
}
\tag{3.1}
```

The same formula holds for the superlevel set $\lbrace b\in I:G(b)\ge\gamma\rbrace$. The level and superlevel at $\gamma=1$ both have dimension zero. Every exponent in $[2/3,1]$ occurs in every such interval. The exponent is $2/3$ for Lebesgue-almost every bet. Rational bets instead give $G(b)=0$, and there are no values strictly between $0$ and $2/3$.

**Proof.** The inverse change of exponent in (G) is

```math
\mu=\frac{2-\gamma}{2(1-\gamma)}.
\tag{3.2}
```

By the classical Jarník–Besicovitch and Güting theorems ([references](#references)), the exact irrationality-exponent level set $\lbrace x:\mu(x)=\mu\rbrace$ and the superlevel set $\lbrace x:\mu(x)\ge\mu\rbrace$ have Hausdorff dimension $2/\mu$, for each finite $\mu\ge 2$. Substitute (3.2). These classical dimension results hold on every interval. One way to see the locality from the global assertion is to use rational translations and rational nonzero scalings, which preserve irrationality exponent, to place a scaled copy of a bounded piece inside a prescribed interval. At $\mu=\infty$, the Liouville set has dimension zero, since it is contained in every set $\lbrace\mu\ge M\rbrace$, of dimension $2/M$; it is nonempty in every interval. The almost-everywhere assertion is Khintchine's $\mu=2$ consequence. Rational boundedness and the exclusion of intermediate exponents come from the main manuscript.

**Attribution.** The superlevel dimension formula is the Jarník–Besicovitch theorem. The exact-level theorem is due to Güting; Beresnevich, Dickinson and Velani give a new proof in *Sets of exact ‘logarithmic’ order in the theory of Diophantine approximation* (2001). The consequence established here is the transfer of these dimension formulas to the poker growth exponent.


## Relation to logarithmic distributions

The envelope theorem in Section 2 concerns growth of $W_b(n)$; it does not assert convergence of a logarithmically weighted empirical distribution. That separate question is treated in [Logarithmic laws for bounded-type bets](bounded_type_logarithmic_laws.md).

For bounded partial quotients, that note identifies the complete logarithmic cluster family with mixtures of the affine-lattice cost laws against the diagonal orbit's occupation limits. It also gives an explicit nonquadratic bet for which logarithmic convergence fails. Thus bounded partial quotients alone are insufficient. Extending distributional transfer to almost every unbounded-type irrational bet remains a further problem requiring control of cusp visits and affine-translation frequencies.

## References

1. J. Kulhia and J. Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker*, 4 December 2026. [Zenodo record 24840890](https://zenodo.org/records/24840890), Theorem 15 and Lemma 27.
2. C. D. Long, *Diophantine growth and empirical distributions of pure-strategy loss in finite poker*. [Manuscript](../../papers/diophantine-distributions/poker_diophantine_distribution.pdf), especially the convergent-block bound, uniform excursion-scale lemma, and exact growth theorem.
3. A. Khintchine, *Einige Sätze über Kettenbrüche, mit Anwendungen auf die Theorie der Diophantischen Approximationen*, Math. Ann. **92** (1924), 115–125. [Original scanned volume](https://gdz.sub.uni-goettingen.de/id/PPN235181684_0092?tify=%7B%22view%22%3A%22info%22%2C%22pages%22%3A%5B119%5D%7D).
4. V. Beresnevich, D. Dickinson and S. Velani, *Measure theoretic laws for lim-sup sets*, arXiv:math/0401118. [Primary research text](https://arxiv.org/pdf/math/0401118), §1.1 and §12.8. Section 1.1 states the Khintchine and Jarník laws in the approximation-function conventions used here.
5. R. Güting, *On Mahler's function $\theta_1$*, Michigan Math. J. **10** (1963), 161–179. [DOI: 10.1307/mmj/1028998868](https://doi.org/10.1307/mmj/1028998868).
6. V. Beresnevich, D. Dickinson and S. Velani, *Sets of exact ‘logarithmic’ order in the theory of Diophantine approximation*, Math. Ann. **321** (2001), 253–273. [DOI: 10.1007/s002080100225](https://doi.org/10.1007/s002080100225) · [Author-hosted PDF](https://mural.maynoothuniversity.ie/id/eprint/10117/1/DD-Sets-2001.pdf). Section 1.1 states Güting's exact-level theorem and the Jarník–Besicovitch comparison.
