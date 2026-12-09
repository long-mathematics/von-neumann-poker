# Separate pure optimality for Player 1 in finite Newman poker

**Research draft, 9 December 2026.** With $n\ge2$ distinct ranks, ante one and available bets $1,\ldots,b$, Player 1 can play optimally without randomizing at cap two exactly when
```math
n\bmod41\in\{0,1,2,16,17,18,24,25,26,40\}.
```
There are **no small exceptions**. The natural density is $10/41$, and the least period is 41 since 41 is prime and the set is nonconstant. Kulhia and Kuikanmäki reported this list for $41\le n\le90$. We give a terminating count criterion and effective periodic classification for every positive integer cap. [Source, §23.4, Theorem 45 and Lemmas 50–51](https://zenodo.org/records/24840890) · [Exact checker](newman_pure_player1.py)

## 1. A scalar optimal defense

Let $k=0,\ldots,n-1$ count the cards higher than a given card. Put $T_s=(s+1)(s+2)/2$, $u=(1+\sum_{s=1}^b T_s^{-2})^{-1}$ and $\phi(y)=y^2-\mathrm{dist}(y,\mathbb Z)^2$. Choose a minimizing scalar level $m$ in $[0,2n-2]$ for
```math
W_n(m)=\phi(n-1/2-m/2)+\sum_{s=1}^b\phi(m/(2T_s)).
```
It is enough to try $m=\lfloor u(2n-1)\rfloor+j$ for $j=-1,0,1,2$, clipping the candidates to the interval. This is the [four-candidate theorem](newman_extension_notes.md#6-a-four-candidate-closed-form). Clipping preserves a minimizer by interval restriction and convexity. The mixed total value is $W_n(m)$. An optimal defense calls bet $s$ with its top $C_s=m/(s+2)$ cards, with a fractional call on the boundary when needed. Checking has zero gain over showdown. Against this defense the gain from betting $s$ at rank $k$ is
```math
\max\{2k-m,-sk,s(C_s-1-2k)\}.
```
These are source Theorem 45 and Lemma 51. In a zero-sum equilibrium, any optimal pure first-player plan must be a best reply rank by rank and must have this chosen defense as a best reply in return. These two conditions also suffice.

## 2. The count criterion

Assume $m\ge6(b+2)$. Write $N_{b+1}=0$. For $1\le s\le b$ define
```math
A_s=\#\{k\ge0:T_s(2k+1)<m\}.
```
Choose $N_s=A_s$, also permitting $A_s+1$ if $m/T_s$ is an odd integer. Let $H_s=N_s-N_{s+1}$. Then **a pure optimal plan exists if and only if** some choices satisfy both conditions below.

1. Every $P_s=sH_s/(s+2)$ is an integer.
2. The sum $\sum_s P_s$ equals $n-1-\lfloor m/2\rfloor$, with one additional bluff allowed if $m$ is even.

For the proof, the bluff term is the same for every bet. All $2k>m$ bluff and $2k=m$ may check or bluff. On high cards the adjacent value lines (starting with zero) differ by $m/T_s-(2k+1)$, strictly decreasing with $s$. Thus exactly the first $N_s$ ranks in descending card order value-bet at least $s$. At an exact crossing the two neighboring actions are available. Crossings for different $s$ are at different ranks because $m>0$ and the $T_s$ increase. Therefore every indicated tie choice is feasible, including the tie between a check and the smallest bet. The term $-sk$ cannot introduce another maximizing action away from $k=0$, and at $k=0$ the largest value gain is positive with $C_s\ge6$. The high and low betting regions are disjoint.

For a fixed bet size $s$, consider the opponent's gain from calling it, in preference to folding. With $P_s$ bluffs below and $H_s$ value bets above the opponent, the gain is $(s+2)P_s-sH_s$. This gain is nondecreasing as the opponent's card increases, including across a card which itself uses the bet. Every high value bet of size $s$ has $k\le C_s/(s+1)-1/2$. Every bluff has $k\ge m/2$. Since $C_s\ge6$ and $m=(s+2)C_s$, the cards $k=\lfloor C_s\rfloor-1$ and $k=\lceil C_s\rceil$ both lie strictly between the two betting regions. They are legal ranks since $C_s\le(2n-2)/3$ and $C_s\ge6$. The defense calls for certain at the former and folds for certain at the latter. For both choices to be best replies their common gain must be zero. This proves necessity of the balance. Conversely, exact balance makes the opponent indifferent throughout the gap and gives the correct signs on either side by monotonicity. Assign any $P_s$ of the available bluffs to size $s$ in a disjoint partition. The resulting plan and the chosen defense are mutual best replies.

## 3. An effective period and the finite prefix

Let $r_s=u/T_s$ and $r_{b+1}=0$. Take $D$ to be the least common denominator of
```math
u,\quad r_s,\quad \frac{s}{s+2}(r_s-r_{s+1})\quad (1\le s\le b).
```
The pure-optimality predicate is periodic with period $D$ from
```math
N=\left\lceil\frac52+\frac{3(b+2)}u\right\rceil
```
onward. The formulas need only a sufficient period and a sufficient starting deck.

Indeed, each minimizer has $|m/2-u(n-1/2)|\le2u$. The completed-square formula and the 2-Lipschitz bound on its rounding energy give this by comparing with the value at the center. Thus $m\ge6(b+2)$ once $n\ge N$. When $n$ increases by $D$, the shift $m\mapsto m+2uD$ preserves minimizing status. In the completed-square objective the center translates by $uD$, and each argument of a periodic rounding term translates by an integer, including $m/(2T_s)$. The shifted point remains in the physical interval since $0<u<1$. The $N_s$ increase by $r_sD$ on both sides of every tie. Each $P_s$ increases by the integer $s(r_s-r_{s+1})D/(s+2)$, and the mandatory and optional low counts both increase by $(1-u)D$. These increments match because summation by parts gives
```math
\sum_{s=1}^b\frac{s}{s+2}(r_s-r_{s+1})
=u\sum_{s=1}^b T_s^{-2}=1-u.
```
Here the consecutive differences of $s/(s+2)$ are $1/T_s$. Thus feasibility is equivalent in both directions under translation. Evaluating §2 for $n=N,\ldots,N+D-1$ gives the full residue list.

For each smaller deck the menu in §1 is exact even at a coincident boundary. Enumerate its maximizing actions rank by rank. To test the guarantee of a plan with action $a_k$ (zero denotes check), start with $\sum_{k:a_k>0}2k$, the gain over the zero-sum showdown if every bet is folded. At each opponent rank and size $s$ add
```math
\min(0,s\,\#\{\text{higher cards betting }s\}-(s+2)\,\#\{\text{lower cards betting }s\}).
```
These numbers minimize independently over the call choices, excluding the opponent's own card. Exact equality with $W_n(m)$ detects a pure optimum. This finite step accommodates every small-deck exception. The [implementation](newman_pure_player1.py) returns the residue classes and exceptions for a supplied integer cap, or answers one deck without enumerating its full period.

## 4. Cap two

Here $u=36/41$, $(r_1,r_2)=(12,6)/41$, and the two bluff increments per deck are $(2,3)/41$. Thus $D=41$ and $N=17$. Applying §2 to $17\le n\le57$ gives the ten classes in the opening statement. The finite test over $2\le n\le16$ finds exactly $n=2,16$, both already included. The checker also compares the result with exhaustive pure plans on decks 2 through 7 at caps 1, 2 and 3, and compares the count criterion with the rank-by-rank test at the first ten decks beyond the sufficient threshold for those caps. The all-deck conclusion uses the translation proof.

The same calculation gives 28 classes modulo 517 at cap 3. At cap 4 it gives exactly $0,1,2,165,355,518\pmod{519}$. Both lists have an empty finite-exception set.
