# Effective algebraic bets from the announced Roth statement

**Christopher D. Long — 7 December 2026**

**Status.** The explicit continued-fraction transfer proved below is unconditional. Its application to every positive algebraic irrational bet assumes the announced effective Roth proposition in `statements_only/EffectiveRoth.lean`. That supplied file contains a statement with `sorry`, not a checked proof. The announcement is an external hypothesis of the algebraic-bet theorem; it is not proved here. Exact source identification appears in §6.

The model is the two-player distinct-card game with a fixed positive bet and no raises. As in the [main manuscript](../../papers/diophantine-distributions/poker_diophantine_distribution.tex), set

```math
W_b(n)=n(n-1)(V(n)-V_1(n)),\qquad
\alpha=\frac b{b+2},\qquad
D=(b+1)(b+4),\qquad \kappa=\frac D{b+2}.
```

Here $V_1$ restricts only the first player to a pure strategy. The finite-game input remains Theorem 15 and Lemma 27 of Kulhia and Kuikanmäki, [*Solutions to Twenty-Eight Problems on von Neumann Poker*](https://zenodo.org/records/24840890), as reproduced and attributed in §2 of the main manuscript.

**Follow-up, 8 December.** The [balanced estimate](balanced_algebraic_bounds.md) reduces the dependence on the Diophantine constant and gives unconditional computable bounds in every degree at a degree-dependent exponent.

## 1. Effective algebraic-bet theorem

**Theorem (assuming the announced effective Roth statement).** Let $b>0$ be algebraic irrational, and let $f\in\mathbb Z[T]$ be irreducible over $\mathbb Q$, with $f(\alpha)=0$, degree $d\ge2$, and coefficient sum $H=\sum_i|f_i|$. For each integer $m\ge0$, put

```math
\eta=\frac1{m+1},\qquad r=3+2\eta,\qquad
\gamma_m=\frac{2(1+\eta)}{3+2\eta}
=\frac{2m+4}{3m+5}
=\frac23+\frac{2}{9m+15}.
```

There is an explicitly computable positive constant $C_{b,m}$ such that, for every integer $n\ge2$,

```math
\boxed{\quad
0\le W_b(n)\le C_{b,m}n^{\gamma_m},\qquad
0\le V(n)-V_1(n)\le2C_{b,m}n^{\gamma_m-2}.
\quad}
```

Consequently, for every specified positive rational $\varepsilon$, one can compute a constant giving

```math
W_b(n)=O_{b,\varepsilon}(n^{2/3+\varepsilon}),\qquad
V(n)-V_1(n)=O_{b,\varepsilon}(n^{-4/3+\varepsilon})
\quad(n\ge2),
```

with effective implied constants. One sufficient choice is

```math
m=\max\left\{0,\left\lceil\frac{2/\varepsilon-15}{9}\right\rceil\right\}.
```

Any specified real $\varepsilon>0$ follows by choosing a smaller positive rational accuracy parameter.

### The short deduction

The announced statement, together with the elementary finite-denominator estimate in §3, gives an explicit $K\ge1$ with

```math
\Vert q\alpha\Vert\ge K^{-1}q^{-1-\eta}\quad(q\ge1).
```

For convergents $p_k/q_k$, therefore,

```math
K^{-1}q_k^{-1-\eta}
\le\Vert q_k\alpha\Vert
\le|q_k\alpha-p_k|< q_{k+1}^{-1},
\qquad q_{k+1}< Kq_k^{1+\eta}.
```

The existing criterion, Theorem 1.1(b) of the main manuscript, has exponent relation

```math
\frac{\gamma}{2(1-\gamma)}=1+\eta
\quad\Longleftrightarrow\quad
\gamma=\gamma_m.
```

This proves the power bound. Section 4 makes the forward proof of that criterion fully explicit, including small deck sizes, so effectivity is not inferred merely from an unspecified big O equivalence. Finally, divide by $n(n-1)\ge n^2/2$ to obtain the value bound.

## 2. The exact announced Roth input

For integers $d\ge2$ and $m\ge0$, define

```math
R(d,m)=2^{\,2^{64}(m+1)^6
\left(\left\lfloor\log_2(d(m+1))\right\rfloor+2\right)^5}.
```

The supplied proposition says that, for the polynomial $f$ above and integers $p,q$ with $q>0$,

```math
R(d,m)(1+\log H)\le\log q
\quad\Longrightarrow\quad
\left|\alpha-\frac pq\right|>q^{-2-1/(m+1)}.
```

The logarithm outside $\log_2$ is natural. There is no coprimality hypothesis on $p,q$. The statement directly provides the discrete exponents $\eta=1/(m+1)$; arbitrary positive accuracy is obtained by the explicit choice of $m$ above.

For a threshold expressed using integers only, take

```math
Q=(3H)^{R(d,m)}.
```

Since $\log3>1$, every $q\ge Q$ meets the announced threshold. The constants here are effective in the algorithmic sense; the very large threshold is not a claim of practical computational efficiency.

## 3. A global Diophantine constant without a finite search

Set

```math
\boxed{\qquad
K=dH\,Q^{\max\{d-2-\eta,0\}}.
\qquad}
```

Then, under the announced input,

```math
\Vert q\alpha\Vert\ge K^{-1}q^{-1-\eta}
\quad\text{for every integer }q\ge1.
```

**Proof.** Choose $p$ nearest to $q\alpha$. Since $0<\alpha<1$, we have $p/q\in[0,1]$. Irreducibility and $d\ge2$ imply that $f(p/q)\ne0$, while $q^df(p/q)$ is an integer. Hence

```math
|f(p/q)|\ge q^{-d},\qquad
\sup_{t\in[0,1]}|f'(t)|\le\sum_i i|f_i|\le dH.
```

The mean value theorem gives

```math
\Vert q\alpha\Vert
=q\left|\alpha-\frac pq\right|
\ge\frac1{dH}q^{1-d}
=\frac1{dH}q^{-1-\eta}q^{-(d-2-\eta)}.
```

For $q< Q$, the last factor is at least $Q^{-\max\lbrace d-2-\eta,0\rbrace}$. For $q\ge Q$, the announced Roth estimate gives the stronger bound $\Vert q\alpha\Vert>q^{-1-\eta}$, and $K\ge1$. This covers every denominator. No search through the enormous range $q< Q$ is needed. ∎

All inputs can be computed from a minimal integral polynomial $g$ for $b$ and a rational isolating interval selecting its positive real root. If $\deg g=d$, take

```math
f(T)=(1-T)^d g\!\left(\frac{2T}{1-T}\right).
```

This is an integral polynomial with root $\alpha$, degree $d$, and leading coefficient $(-1)^d g(-2)\ne0$. Since $\mathbb Q(\alpha)=\mathbb Q(b)$, it is irreducible over $\mathbb Q$. Its coefficient sum is computable and satisfies $H_1(f)\le2^dH_1(g)$. Taking the primitive part can reduce this height but is not required by the announced statement.

## 4. Explicit transfer to the poker bound

This section is unconditional: let $b>0$ be any irrational bet, $\eta\ge0$, and $K\ge1$, and assume

```math
\Vert q\alpha\Vert\ge K^{-1}q^{-1-\eta}
\quad(q\ge1).
```

Define

```math
q_*=\left\lceil\frac2\alpha\right\rceil,\qquad
A_b=\max\left\{
\frac bD\left(\kappa+\frac{b+3}{2}\right)^2,
\frac{3(b+1)(b+2)^2}{D}
\right\},\qquad
\gamma=\frac{2(1+\eta)}{3+2\eta},\quad r=3+2\eta.
```

Choose an integer $N$ satisfying

```math
N\ge\max\left\{2,\ q_*^r,
(4\kappa K)^{r/(2+\eta)}\right\}.
```

For algebraic $b$ and the rational $\eta$ used above, these are algebraic quantities. An integer upper bound can be computed by rounding certified upper approximations upward. One valid all-deck constant in §1 is

```math
\boxed{\qquad
C_{b,m}=\max\left\{
A_b(K^2+1),\ \frac bD N^{2-\gamma_m}
\right\}.
\qquad}
```

**Proof of the explicit transfer.** The convergent-block construction in Lemma 3.1 of the main manuscript gives, for every convergent denominator $q\ge q_*$ and $n\ge4\kappa q$, an admissible pair with

```math
|e|\le\kappa q+\frac12,\qquad
|\sigma|\le\frac{3(b+2)}{2q},\qquad c=n-\frac12.
```

Its finite-game cost satisfies

```math
\begin{aligned}
W_b(n)
&\le\frac1D\left[
b\left(|e|+\frac{b+2}{2}\right)^2
+(b+1)(b+2)|\sigma|(c+|e|+1)
\right]\\[2pt]
&\le A_b\left(q^2+\frac nq\right).
\end{aligned}
```

For the last inequality, use $q\ge1$, $\kappa q\le n/4$, and $c+|e|+1\le n+\kappa q+1\le2n$. The admissibility checks are precisely those in the existing block construction; no new model assumption is introduced.

Now let $n\ge N$, and take the first convergent denominator $q'$ strictly exceeding $n^{1/r}$. Its predecessor $q$ satisfies $q\le n^{1/r}$, so

```math
n^{1/r}< q'< Kq^{1+\eta}\le K n^{(1+\eta)/r}
=K n^{\gamma/2}.
```

The definition of $N$ ensures $q'\ge q_*$ and $n\ge4\kappa q'$. Applying the block bound at $q'$ yields

```math
W_b(n)\le A_b\left(q'^2+\frac n{q'}\right)
\le A_b(K^2+1)n^\gamma.
```

For $2\le n< N$, the no-bet candidate in the finite-game minimum gives

```math
0\le W_b(n)\le\frac bD\left(n-\frac12\right)^2
\le\frac bD n^2
\le\frac bD N^{2-\gamma}n^\gamma.
```

This proves the all-deck constant. ∎

In particular, for a specified tolerance $\delta>0$, any integer deck-size cutoff satisfying

```math
N_{\mathrm{value}}\ge
\max\left\{2,\left(\frac{2C_{b,m}}\delta\right)^{1/(2-\gamma_m)}\right\}
```

guarantees $V(n)-V_1(n)\le\delta$ for every $n\ge N_{\mathrm{value}}$.

## 5. What is strengthened, and the endpoint

The advance furnished by the announced input is effectivity: the familiar algebraic-bet power bounds now have computable constants and finite-deck cutoffs. The poker transfer introduces no new irrationality exponent. Together with the existing lower-excursion theorem, these bounds give upper growth exponent exactly $2/3$ for algebraic irrational bets; they do not assert a pointwise asymptotic.

For quadratic bets, the elementary estimate in §3 already gives

```math
\Vert q\alpha\Vert\ge(2H)^{-1}q^{-1}
\quad(q\ge1).
```

Thus §4 applies with $\eta=0$ and $K=2H$, yielding an unconditional effective $O_b(n^{2/3})$ bound without the announcement. This is the bounded-type endpoint already covered by the [quadratic program](../quadratic-bets/README.md).

For algebraic bets of higher degree, the announced input with $\eta>0$ does not establish $O(n^{2/3})$, bounded partial quotients, or a logarithmic growth bound. The existing criterion still makes the endpoint equivalent to bounded partial quotients. No empirical distribution or logarithmic distribution is asserted by this effective growth theorem.

## 6. Source identification and audit scope

- **Announcement reference:** [ABC/Vojta announced-results page](https://www.alphaxiv.org/abs/2612.abc-vojta-announced-results), as supplied with the archive. The mathematical input was read from the archive itself; the page was not independently retrievable during this addition.
- **Supplied archive:** `statements_only.tar.gz`, SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`.
- **Exact member:** `statements_only/EffectiveRoth.lean`, SHA-256 `c7f5da17aac794d893f722db38bf2534de79d57581eecdd2e53d6f3cf576f548`.
- **Lean identifiers:** `EffectiveRoth.ExplicitBounds.RothTheorem.rothExplicitThreshold` and `EffectiveRoth.ExplicitBounds.RothTheorem.rpow_lt_abs_sub_of_rothExplicitThreshold`.
- **Proof status:** the file defines `Statement` and ends with `theorem statement : Statement := sorry`. This addition records the announced hypothesis and proves its poker consequence; it neither redistributes the source archive nor claims to verify an effective Roth proof.

The audit checks the exact threshold and quantifiers, the finite-denominator argument, the polynomial substitution, convergent estimates, feasibility and constants in the existing poker construction, small deck sizes, and the conversion from total loss to value error. These are analytic proofs and source checks, not proof-assistant verification. See the [repository audit record](../../docs/audit-record.md).
