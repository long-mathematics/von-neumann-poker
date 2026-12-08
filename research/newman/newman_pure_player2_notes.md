# A complete classification of pure optimal second-player strategies in finite Newman poker

Derived during the review of Jaakko Kulhia and Jari Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker* (2026), [Zenodo record 24840890](https://zenodo.org/records/24840890), especially Theorem 45, Lemmas 50–51 and 56, and the open question in Section 23.4.

**Status.** This is a mathematical derivation from the paper's scalar minimax formula. It has been independently audited in the accompanying research workflow and checked against exact finite computations. It is not a Lean formalization, and priority outside the cited paper has not been investigated. “Pure optimal second-player strategy” does not require a pure optimal strategy for the first player.

## 1. Main theorem

Consider a deck of `n >= 2` cards dealt without replacement and available bets `1,...,b`, with `b >= 2`. Define

```math
T_s=\frac{(s+1)(s+2)}2,\qquad
u_b=\left(1+\sum_{s=1}^bT_s^{-2}\right)^{-1},\qquad
H_b=\operatorname{lcm}(T_1,\ldots,T_b).
```

Write

```math
\frac{H_b}{u_b}=\frac{P_b}{Q_b}
```

in lowest terms, with positive coprime integers `P_b,Q_b`.

**Theorem.** Player 2 has a pure optimal strategy if and only if at least one of the following holds:

1. `n = 2`;
2. `(b,n)` is one of `(2,5)`, `(3,9)`, `(4,14)`;
3. there is an integer `q >= 1` such that

```math
\boxed{0\le Q_b n-P_bq\le Q_b.}
\tag{1}
```

The third alternative is equivalent to

```math
\boxed{
n\bmod P_b\in
\{Q_b^{-1}j\bmod P_b:0\le j\le Q_b\}.
}
\tag{2}
```

In that alternative, an explicit pure optimal strategy calls bet `s` with exactly its highest

```math
\boxed{C_s=\frac{2H_bq}{s+2}}
\tag{3}
```

cards. The counts in the exceptional alternatives are:

| Deck size | Bet cap | Call counts `(C_1,...,C_b)` |
|---:|---:|---|
| 2 | any `b >= 2` | `(1,...,1)` |
| 5 | 2 | `(3,2)` |
| 9 | 3 | `(5,4,3)` |
| 14 | 4 | `(8,6,5,4)` |

Thus the second-player half of the open question in Section 23.4 admits a complete classification for every integer bet cap, with only four types of exceptions to its periodic part.

### The case `b = 2`

Here `u=36/41`, `H=6`, and `(P,Q)=(41,6)`. The inverse of 6 modulo 41 is 7, so

```math
\boxed{
\text{Player 2 has a pure optimal strategy}
\iff
n\in\{2,5\}\ \text{or}\quad
n\bmod41\in\{0,1,7,14,21,28,35\}.
}
```

This proves, for every deck size, the seven residue classes observed in the paper only for `41 <= n <= 90`, and identifies the small exceptions.

## 2. Scalar compression and its equality condition

Lemma 50 says any pure optimal strategy of Player 2 may be replaced by one that calls each bet `s` with its `C_s` highest cards, where `C_s` is an integer between 0 and `n`. By Lemma 51, Player 1's best-response total against this strategy is

```math
U_n(C)=\sum_{k=0}^{n-1}
\max\left\{0,\ 2k-\min_s(s+2)C_s,
\ \max_{1\le s\le b}s(C_s-1-2k)\right\}.
\tag{4}
```

Let

```math
m=\min_s(s+2)C_s,\qquad C'_s=m/(s+2).
```

Then `0 <= m <= 3n`, every `C'_s <= C_s`, and Theorem 45 gives

```math
U_n(C)\ge U_n(C')=W_{n,b}(m)\ge F_b(n),
\tag{5}
```

where `F_b(n)=n(n-1)V(n,b)` and

```math
W_{n,b}(m)=\sum_{k=0}^{n-1}
\max\left\{0,2k-m,
\max_{1\le s\le b}\left(\frac{sm}{s+2}-s(2k+1)\right)\right\}.
\tag{6}
```

If `C` is optimal, both inequalities in (5) are equalities. All summands in its first comparison are nondecreasing. Consequently, if the value-bet line

```math
\ell_s(k)=\frac{sm}{s+2}-s(2k+1)
```

attains the maximum in (6) at even one card, then

```math
\boxed{C_s=m/(s+2).}
\tag{7}
```

Indeed, a strict increase in `C_s` would strictly increase that summand. The argument applies also when the line is tied with another line or with zero. This use of tied lines is useful in obtaining the short finite list below.

A minimizing `m` obtained from pure counts is an integer. It is positive, because the right derivative of `W` at zero is `-(n-1)<0`; hence it is at least 3, since it equals `(s+2)C_s` for some positive integer count.

## 3. Which value-bet lines are active?

Set `ell_0=0`. Consecutive value-bet lines satisfy

```math
\ell_s(k)-\ell_{s-1}(k)=\frac m{T_s}-(2k+1).
\tag{8}
```

These increments decrease with `s`. For `s<b`, line `s` therefore attains the nonnegative value-bet envelope precisely when the closed interval

```math
I_s(m)=\left[\frac m{T_{s+1}},\frac m{T_s}\right]
\tag{9}
```

contains the positive odd integer `2k+1`. The top line `b` attains it at some card exactly when `m>=T_b`; in that case the card `k=0` suffices.

These are actual cards in the deck: any odd number under consideration is at most `m/T_1=m/3<=n`, so its `k` is less than `n`. The bluff term is negative at those cards, because `2k+1<=m/3` implies `2k-m<0`. Thus this criterion also detects attainment of the full maximum in (6).

If every bet line is active, (7) forces every count to be canonical. Its integrality is equivalent to

```math
m\in\operatorname{lcm}(3,\ldots,b+2)\mathbb{Z}
=2H_b\mathbb{Z}.
\tag{10}
```

For completeness, `H_b = lcm(3,...,b+2)/2` for `b>=2`. Put `M=lcm(3,...,b+2)`. Every `2T_s=(s+1)(s+2)` divides `M` because the factors are coprime, with the case `s=1` using `6|M`. Thus `2H_b|M`. Conversely every integer `k` in `{3,...,b+2}` divides `2T_{k-2}`, so `M|2H_b`.

## 4. Canonical pure strategies and the residue condition

The positive bluff and positive value-bet contributions never occur at the same card. Put

```math
\phi(y)=\sum_{k\ge0}(2y-(2k+1))^+
=y^2-\operatorname{dist}(y,\mathbb{Z})^2\qquad(y\ge0).
```

Summing the positive increments in (8) gives, for `0<=m<=3n`,

```math
W_{n,b}(m)=B_n(m)+G_b(m),
\quad B_n(m)=\sum_{k=0}^{n-1}(2k-m)^+,
\quad G_b(m)=\sum_{s=1}^b\phi\!\left(\frac m{2T_s}\right).
\tag{11}
```

No omitted high card contributes to the extended sums, by the card-index bound in Section 3.

A scalar minimum has `m<2n`. Indeed, after `max(3,2n-2)` the bluff sum is zero and the `k=0` value envelope is strictly increasing. This also handles `n=2`, for which the last minimizing level can be 3.

At a candidate minimizing canonical level `m=2H_bq`, write `x=H_bq`. The necessary bound `m<2n` ensures `k=x` is a physical card. Every `x/T_s` is an integer, so the value part in (11) is differentiable. The only kink comes from the bluff at `k=x`, and the one-sided derivatives are

```math
\boxed{
W'_-(2H_bq)=\frac{H_bq}{u_b}-n,
\qquad
W'_+(2H_bq)=\frac{H_bq}{u_b}-n+1.
}
\tag{12}
```

Convexity gives a scalar minimum exactly when

```math
\frac{H_bq}{u_b}\le n\le\frac{H_bq}{u_b}+1,
```

which is (1). Conversely, (1) implies `x<=u_b n<n`, so the derivative formulas are applicable and the canonical counts are valid deck counts. Theorem 45 then proves the strategy is optimal.

Since `gcd(P_b,Q_b)=1` and `P_b>Q_b`, (1) is equivalent to the `Q_b+1` distinct residues (2). For `n>=2`, the integer `q` automatically is positive.

## 5. A uniform finite reduction for noncanonical strategies

Suppose an optimal pure strategy is not canonical, and let `s` be the first inactive value-bet line. All preceding lines are active, so

```math
M_s:=\operatorname{lcm}(3,\ldots,s+1)\mid m,
```

with `M_1=1`.

If `s<b`, its closed interval (9) has no odd integer. An interval of length at least 2 always contains an odd integer, so

```math
\frac{4m}{(s+1)(s+2)(s+3)}<2,
\qquad
m<\frac{(s+1)(s+2)(s+3)}2.
\tag{13}
```

For `s=6,...,11`, the respective values of `M_s` are `420,840,2520,2520,27720,27720`, all exceeding the bound in (13). For `s>=12`, the least common multiple of the four consecutive integers `s-2,s-1,s,s+1` is at least their product divided by 12, which is greater than the right side of (13). This is the same elementary divisibility estimate used in the paper's Lemma 56. Hence `s<=5`.

Testing the few multiples left by (13), including the endpoints in (9), gives:

| First inactive line `s<b` | Multiples allowed by (13) | Levels whose interval actually has no odd integer |
|---:|---|---|
| 1 | `3,...,11` | `7,8` |
| 2 | `3,6,9,12,15,18,21,24,27` | `3,12,15` |
| 3 | `12,24,36,48` | `24,48` |
| 4 | `60` | none |
| 5 | `60,120` | `60` |

If instead `s=b`, inactivity requires `m<T_b`. For `b>=3`, divisibility by `M_b` gives `m>=b(b+1)>T_b`, a contradiction. For `b=2`, it gives only `m=3`.

We conclude that every noncanonical optimal pure strategy has

```math
\boxed{m\in\{3,7,8,12,15,24,48,60\}.}
\tag{14}
```

This is independent of both the deck size and the bet cap.

## 6. Exact elimination of the finite levels

For fixed `m`, put `C_hat_s=ceil(m/(s+2))`. If a pure strategy with scalar level `m` is optimal, these rounded canonical counts are optimal as well. They are coordinatewise no larger than the original counts, and a binding count remains binding, so their scalar minimum is still `m`. It suffices to examine them.

### Possible deck sizes

With `x=m/2`, at a scalar minimum `m<2n`, (11) gives

```math
W'_-(m)=-n+A_-(m,b),\quad
A_-(m,b)=\lceil x\rceil+
\sum_{s=1}^b\frac{\lceil x/T_s-1/2\rceil}{T_s},
```

```math
W'_+(m)=-n+A_+(m,b),\quad
A_+(m,b)=1+\lfloor x\rfloor+
\sum_{s=1}^b\frac{\lfloor x/T_s+1/2\rfloor}{T_s}.
\tag{15}
```

Thus `A_-<=n<=A_+`. Both endpoints are nondecreasing with the bet cap, and terms with `T_s>m` vanish. The following cap-independent bounds leave at most one integer `n` in each case:

| Level `m` | `A_-(m,2)` | `A_+(m,infinity)` | Only possible `n` |
|---:|---:|---:|---:|
| 3 | `2` | `7/3` | 2 |
| 7 | `9/2` | `9/2` | none |
| 8 | `9/2` | `11/2` | 5 |
| 12 | `41/6` | `119/15` | 7 |
| 15 | `53/6` | `28/3` | 9 |
| 24 | `41/3` | `625/42` | 14 |
| 48 | `82/3` | `144/5` | 28 |
| 60 | `205/6` | `5899/165` | 35 |

The infinity symbol in this table means the finite stabilized sum; only triangular numbers at most `m` contribute.

### Rounding obstructions

At any single card, a rounded value-bet line above the scalar envelope makes equality in (5) impossible. The following witnesses rule out all disallowed caps. “Scalar bound” bounds the full scalar maximum in (6) at that card; the bluff term there is negative.

| Level `m` | Excluded caps | Witness `(s,k)` | Rounded value `s(C_hat_s-1-2k)` | Scalar bound |
|---:|---|---|---:|---:|
| 7 | `b>=2` | `(2,0)` | 2 | `3/2` |
| 8 | `b>=3` | `(3,0)` | 3 | 2 |
| 12 | `b>=3` | `(3,0)` | 6 | `21/5` |
| 15 | `b=2` | `(2,0)` | 6 | `11/2` |
| 15 | `b>=4` | `(4,0)` | 8 | 6 |
| 24 | `b=3` | `(3,0)` | 12 | `57/5` |
| 24 | `b>=5` | `(5,0)` | 15 | `85/7` |
| 48 | `b>=3` | `(3,1)` | 21 | 20 |
| 60 | `b>=5` | `(5,1)` | 30 | 28 |

For example, at `m=48` and `k=1`, the scalar envelope over all positive integer bets has maximum 20 (at bet 4), while rounding the bet-3 call count to 10 gives 21. Every cap at least 3 therefore fails, even when bet 4 is unavailable.

The remaining possibilities are:

| Level `m` | Remaining caps | Classification |
|---:|---|---|
| 3 | every `b>=2` | exception `n=2` |
| 8 | `b=2` | exception `n=5` |
| 12 | `b=2` | canonical |
| 15 | `b=3` | exception `n=9` |
| 24 | `b=2` or `b=4` | canonical for `b=2`; exception `n=14` for `b=4` |
| 48 | `b=2` | canonical |
| 60 | `b=2,3,4` | canonical |

No computer search is needed to check these witness inequalities: each scalar bound follows by the decreasing increments (8).

### Verifying the four exceptional strategies

For `n=2`, all counts equal to 1 give `U=0=F`.

At the other three exceptions, (15) specializes to:

| `(b,m)` | `A_-` | `A_+` | Required deck size |
|---|---:|---:|---:|
| `(2,8)` | `9/2` | `11/2` | 5 |
| `(3,15)` | `134/15` | `139/15` | 9 |
| `(4,24)` | `83/6` | `89/6` | 14 |

Thus each listed `m` minimizes the scalar objective at its deck size. Direct substitution gives:

| `(b,n,m)` | Positive card contributions for both `U(C_hat)` and `W(m)` | Total `F_b(n)` |
|---|---|---:|
| `(2,5,8)` | `2` at `k=0` | 2 |
| `(3,9,15)` | `6,2,1` at `k=0,1,8` | 9 |
| `(4,14,24)` | `12,6,3,1,2` at `k=0,1,2,3,13` | 24 |

All other card contributions are zero. Equality in (5) proves optimality of the integer call counts. This completes the main theorem.

## 7. Period, density and examples

The paper's correction period `L_b` is the least positive integer `L` for which every `2u_bL/(s+2)` is integral. By (10), this is equivalent to `u_bL/H_b` being an integer. Since `H_b/u_b=P_b/Q_b` in lowest terms, its least solution is

```math
\boxed{L_b=P_b.}
```

There are exactly `Q_b+1` periodic admissible residues, so the density of deck sizes admitting a pure optimal second-player strategy is

```math
\boxed{\frac{Q_b+1}{P_b}.}
```

The finitely many exceptional deck sizes do not change that density.

| Bet cap `b` | `H_b` | `u_b` | Period `P_b` | Number of residues `Q_b+1` | Nonperiodic exceptions |
|---:|---:|---:|---:|---:|---|
| 2 | 6 | `36/41` | 41 | 7 | `2,5` |
| 3 | 30 | `450/517` | 517 | 16 | `2,9` |
| 4 | 30 | `150/173` | 173 | 6 | `2,14` |
| 5 | 210 | `22050/25481` | 25481 | 106 | `2` |
| 6 | 420 | `176400/204073` | 204073 | 421 | `2` |

For example, at cap 4 the inverse of 5 modulo 173 is 104. The periodic residue set is `{0,1,35,70,104,139}`, in addition to the exceptions `n=2,14`.

## 8. Scope and computational certificate

This resolves pure optimality of **Player 2** for every finite integer bet cap `b>=2`. It does not characterize pure optimality of Player 1, nor replace the paper's different classification of equilibria in which both players are pure.

The companion [newman_pure_player2_check.py](newman_pure_player2_check.py) uses only exact integers and rational numbers. It verifies the finite reduction tables and rounding witnesses, and compares the theorem with direct minimization of the paper's scalar objective and with all rounded integer call-count vectors on a bounded test grid. The finite tables above supply the proof; the scan is a separate implementation check.
