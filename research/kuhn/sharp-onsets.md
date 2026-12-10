# Sharp deck-size onsets for the two Kuhn loss formulas

**Research draft, 9 December 2026.** In the distinct-rank Kuhn game with ante one and fixed bet two, every formula in Kulhia and Kuikanmäki's Table 5 holds from its first legal deck. Thus **3 is the least common cutoff for each player**. For every positive rational bet the least cutoff, separately for each residue and each player, is computable by a terminating finite procedure. The second-player procedure is implemented for an input bet. We use the [rational-period theorem](rational-periods.md) and its notation. The source supplied the conjectures, equilibrium and exact bet-two computations for decks 3 through 72. [Source, Tables 1 and 5 and §§6–10](https://zenodo.org/records/24950569)

| Bet two, $r=n\bmod 6$ | $W_1$ on $r\bmod12$ | First deck | $W_1$ on $(r+6)\bmod12$ | First deck | $W_2$ on $r\bmod6$ | First deck |
|---|---:|---:|---:|---:|---:|---:|
| 0 | $2/3$ | 12 | $5/3$ | 6 | $n/6-2/3$ | 6 |
| 1 | 0 | 13 | 0 | 7 | 0 | 7 |
| 2 | $1/3$ | 14 | $4/3$ | 8 | $n/6+4/3$ | 8 |
| 3 | 0 | 3 | 2 | 9 | $n/3-1$ | 3 |
| 4 | 1 | 4 | 0 | 10 | $n/2+1$ | 4 |
| 5 | $2/3$ | 5 | $2/3$ | 11 | $n/3-1/3$ | 5 |

In a class modulo $D$, its **first deck** is the least legal member from which the formula holds on every later member. Its value is the last exception plus $D$, or the first member at least 3 if there is no exception. Across all classes the **common cutoff** is one plus the largest exception, or 3 if there are none.

## 1. Four-block witnesses and the first-player lower bound at bet two

Use the pure plan $B^lF^fK^kB^H$ in increasing rank order. Here $F$ checks and folds, $K$ checks and calls, $H=2l$ and $t=f-k\ge0$. Its guarantee $G$, summed over ordered deals, is

```math
G=2ln-l(l+1)-2H^2-2lt-t(t-1)-2\lfloor k^2/4\rfloor-2kH .
```

To obtain the first three terms, start with Player 2 folding to a bet and checking after a check. Opening at rank $c$ improves on the showdown by $2(n-c)$. Calling an opening changes the return by $z=2B^+-4B^-$, positive on the low bets, zero between the betting blocks, and $4-6i$ on the $i$-th high bet. Add the negative parts (with their signs) to the opening gains. For Player 2's decision after a check, the changes $w$ on the four successive blocks are $-2t$, $2(i-t)$, $2(k+1-2i)$, and $-2k$, with $i$ starting at 1 in each block. Their negative terms sum to the four remaining terms of $G$.

Starting at the following decks, increase $(l,f,k,H)$ by $(1,5,4,2)$ each time the deck increases by 12.

| Starting deck | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $l$ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 |
| $f$ | 2 | 2 | 3 | 3 | 4 | 5 | 5 | 4 | 5 | 5 | 6 | 6 |
| $k$ | 1 | 2 | 2 | 3 | 3 | 3 | 4 | 3 | 3 | 4 | 4 | 5 |

These are legal plans throughout each class and $t$ stays nonnegative. Write $M_n=n(n-1)V(n)$ for the mixed value summed over ordered deals. Source Theorem 2 gives $M_n=-(n^2-1)/12+\phi(1-\phi)+2\psi(1-\psi)$ above its bound $n_0=7$, with $\phi=\{(n-1)/6\}$ and $\psi=\{(n-1)/3\}$. Exact mixed strategies in the checker certify the same value on 3–6 cards by evaluating both players' best replies. The block counts satisfy $n=3l+2k+t$, so the guarantee simplifies to
```math
G=-3l^2-l-t(t-1)-2\lfloor k^2/4\rfloor .
```
Adding 12 cards sends $(l,k,t)$ to $(l+1,k+4,t+1)$. The change in $G$ is $-6l-4k-2t-12=-2n-12$. The mixed value $M_n$ changes by exactly the same amount because its fractional parts repeat. Hence the loss of these witnesses repeats every twelve cards. On decks 3 through 14 their guarantees are $0,-2,-2,-4,-4,-6,-8,-8,-10,-12,-14,-16$. Subtracting from $M_n$ gives the twelve losses in the table. [Exact seeds and mixed-value certificates](check_sharp_onsets.py)

It remains to show that no pure plan improves the guarantee. The minimizing opponent can choose a pure best reply. Every terminal payoff is odd ($\pm1$ or $\pm3$), and there are $n(n-1)$ deals, so the summed guarantee of any pure plan is even. In eleven classes the witness comes within strictly less than two of the mixed value. Any improvement there would exceed the mixed value.

On the remaining class $n=12q+9$ the witness loses exactly two, so an improvement would require a pure optimum. Apply source Theorem 5(a), valid here already at $n=9$. Its two boundary ranks are $d_1=2q+2$ and $d_2=8q+7$. Both mixing fractions are nonzero. A canonical optimum bets or check-folds through $d_1$, check-calls at $d_2$, and has twice as many high opening bets as low opening bets. Write $m$ for the check-calls strictly between the boundaries and $h$ for those above $d_2$. The middle has $D=6q+4$ cards. The opponent's change in payoff to Player 1 from betting after a check must vanish at both mixing ranks. From $w=2(K^+-K^--F^+)$, where the superscripts count ranks strictly above and below the opponent's card, this requires
```math
w(d_2)/2=h-m=0,\qquad w(d_1)/2=2m+h+1-D=0.
```
Thus $h=m=2q+1$. There are $4q+2$ cards above $d_2$, each a high opening bet or a check-call. Exactly $2q+1$ of them must open, contradicting the requirement that their number equal twice the number of low opening bets. This excludes a pure optimum for every deck in this class, including 9 and 21. The table therefore gives the unrestricted optimum among all pure first-player plans. Twelve is the least period. The entries at residues 0, 4 and 6 rule out periods 4 and 6, and every proper divisor of twelve divides one of these. [Source, Theorem 5(a) and Lemma 1](https://zenodo.org/records/24950569)

## 2. An exact rank formula for Player 2 at any positive bet

Let $C$ be the number of calls to an opening and $T$ the number of bets after a check. By the [two-block reduction](rational-periods.md#3-player-2-eventual-affinity-and-positive-slopes), the calls may be placed at the top and the bets at both ends. For $i=\lfloor bT/(2+2b)\rfloor$, define

```math
J=\min_{j\in\{i,i+1\}}\max(-2j,b(2j-T)),\quad
A=\max(2n-(2+b)C,2),\qquad D=b(\max(C,T)-1).
```

The best return at rank $c$, **relative to the checked showdown at that rank**, is exactly

```math
\max\{A-2c,\ J,\ D-2b(n-c)\}. \tag{1}
```

For the opening action the two pieces are $2(n-c)-(2+b)C$ and $b(C-1)-2b(n-c)$. The first applies when $C\le n-c$, the second when $C\ge n-c+1$. Their maximum selects the correct one at integer counts, including the excluded equal-rank card. For the check actions, the corresponding three pieces are $-2(c-1),J,b(T-1)-2b(n-c)$. Below the pivot all low betting ranks use the first piece, and the ordinary high betting ranks use the last. The gap between blocks has return $J=\min(-2i,b(2i+2-T))$. At the pivot the return is $\max(-2i,b(2i+1-T))$. If the pivot goes to the bottom this equals the first piece there. If it goes to the top it is the maximum of the gap and high pieces there. The pieces for the low and high extremes bound the respective check actions below everywhere, since at most $c-1$ bets can be below and at most $n-c$ above. This also covers adjacent blocks and $T=0$. Taking the maximum with opening proves (1).

Summing (1) gives the whole best return, since showdown sums to zero. It can be evaluated in constant many arithmetic operations. Split the ranks at the intersection of the descending and ascending lines, clipped to the deck. Sum the positive excess of each line over $J$ on its side as an arithmetic progression. For fixed $T$ the sum is convex in $C$ under the real extension of (1), so a binary search on integer $C$ finds its minimum. This gives an exact finite-deck calculation even when the two ramps overlap. [Rational-bet implementation](second_onsets.py)

## 3. A finite box containing every competing second-player strategy

Write $m=n-1$, $g=b/(2+b)$, $k=b/(1+b)$, $h=g/(1+b)$, $\lambda=(1-g)m$, $\mu=hm$ and $\nu=(1-k)m$. Set $s=\lfloor\mu\rfloor$, $v=\lfloor\nu\rfloor$, $u=n-s-v$, $x=C-\lambda$, $z=C-T$, $a=bv-ku$ and $d=ku$. Use $t_+=\max(t,0)$. For $n\ge n_0(b)$ the excess $E$ of the summed best return over the mixed value obeys

```math
E\ \ge\ -2\{\mu\}-b\{\nu\}
 +a x_+ + ((2+b)s-a)(-x)_+ + d z_+ + (bv-d)(-z)_+. \tag{2}
```

In (1) keep the descending piece on the bottom $s$ ranks, the constant on the middle $u$, and the ascending piece on the top $v$. In the middle, $J\ge-kT$ by intersecting its two defining lines with real $j$. At $C=T=\lambda$ use $-k\lambda=-2\mu$ as the middle baseline. These baseline returns agree with the source equilibrium's best returns everywhere except $d_1=s+1$ and $d_2=n-v$. At those ranks the middle baseline falls short by $2\{\mu\}$ and $b\{\nu\}$, respectively, by source Lemma 14. The changes in the three retained pieces are $(2+b)(-x)_+$, at least $-k(x-z)$, and $bx+b(-z)_+$. Collecting their sums proves (2). In particular the bound applies to all integer $C,T$, however far they are from equilibrium. [Source, Theorem 2 and Lemma 14](https://zenodo.org/records/24950569)

At bet two and $n\ge73$, all four coefficients in (2) are at least $n/4$. Check $73,\ldots,78$ and observe that all four increase by 2 per six cards. Each target expression is at most $n/2+2$, so any strategy attaining or beating it has $|x|+|z|\le (n/2+6)/(n/4)<3$. Enumerate the slightly larger box $|x|,|z|\le3$.

On increasing $n$ by 6 with fixed offsets, both counts increase by 3, $J$ decreases by 2, $A$ stays fixed and $D$ increases by 6. At $n=73,\ldots,78$ the two ramps above the middle in (1) fit without overlap for all candidates: their inclusive lengths $\lfloor(A-J)/2\rfloor$ and $1+\lfloor(D-J)/4\rfloor$ are nonnegative and sum to at most $n$. They grow by 1 and 2 per step, preserving separation. Thus the excess above the proposed formula is a polynomial of degree at most two in the number of periods, by the two arithmetic sums and the mixed-value formula. For each candidate the checker verifies at three successive points that its second difference is zero, its initial value nonnegative and its slope nonnegative. On each class a candidate has zero gap and zero slope. For $3\le n\le72$ the checker independently minimizes (1) over all $(C,T)$. This proves all six lines on every deck. [Bet-two certificate](check_sharp_onsets.py)

## 4. Computing sharp cutoffs for arbitrary rational bets

### Player 2

On each residue modulo $D_2$, each coefficient in (2) is affine in $n$. Its limiting ratio to $n$ is either $kg$ or $k(1-g)$, since $u/n\to g$. Take $\delta=\min(kg,k(1-g))/2$. On the class advance to the first $N\ge n_0$ where all four are at least $\delta N$. They then remain at least $\delta n$. Source Theorem 27(b) bounds the optimal loss by $\max(2,b)n$. Inequality (2) now encloses every minimizer from $N$ on in the fixed, effectively enumerable box
```math
|C-\lambda|+|C-T|\le (\max(2,b)+(2+b)/N)/\delta .
```

Increasing $n$ by $D_2$ adds $(1-g)D_2$ to $C,T$ and $hD_2$ to $i$, all integers. Hence $A$ stays fixed, $J$ decreases by $2hD_2$ and $D$ increases by $b(1-g)D_2$. The two ramp lengths grow by the integers $hD_2$ and $(1-k)D_2$, and the gap between them grows by $gD_2$. Advance until all counts fit the deck and both nonnegative ramps fit without overlap. Feasibility then persists. Each candidate excess is now polynomial of degree at most two. Its quadratic term cancels: the middle term contributes $-2h n^2$, the two ramp sums contribute $h^2 n^2$ and $b(1-k)^2 n^2$, and their total quadratic coefficient equals the mixed value's $-b^2/((1+b)(2+b)^2)$. Equivalently the checker verifies the vanishing second difference exactly for each candidate after proving the polynomial degree bound.

Take the least slope, then the least intercept at that slope. Compute the last crossing with each larger slope by rational division. From the resulting certified deck onward this line wins. On each earlier legal deck in the class, evaluate (1) exactly, subtract the mixed value, and record each disagreement. Above $n_0$ use Theorem 2. Below it the program solves the actual finite game by rational linear programming. It uses the first player's opening and check-call probabilities and two variables for the opponent's worst payoff changes at each rank. A constant shift gives a feasible starting slack basis, and Bland's rule terminates the exact simplex calculation. This final finite comparison gives the sharp onset even if an early deck agrees and a later one fails.

| Bet | Period $D_2$ | All second-player exceptional decks | Least common cutoff |
|---:|---:|---|---:|
| $1/2$ | 15 | 3, 4, 8, 13, 17, 23, 28, 38 | **39** |
| 1 | 6 | 8 | **9** |
| 2 | 6 | none | **3** |
| 3 | 20 | 3, 4, 10, 23 | **24** |

For example, at bet $1/2$ the line on $n\equiv8\pmod{15}$ is $11n/150+37/25$. It fails on 8, 23 and 38 cards and holds from 53 in its class. At bet 3 the line on $n\equiv3\pmod{20}$ is $9n/25+231/50$ and first holds permanently at 43. The program prints every class's slope, intercept, first deck and exception list. The unit-bet exception agrees with source Corollary 13. [Program](second_onsets.py) · [Unit-bet formulas](https://zenodo.org/records/24950569)

### Player 1

Here is a finite algorithm for $b=p/q>0$ in lowest terms. It can be expensive because the number of actions in the two boundary windows grows with the bet-dependent regret budget. The [periodicity proof, §2](rational-periods.md#2-player-1-eventual-periodicity) supplies the sorting of the three ordinary intervals and the regret decomposition $E=S+R_z+R_w$. The following choices make its finite search and stopping rule effective.

1. Take the explicit budget $C=C_1(b)$ and threshold $n_3(b)$ of source Theorem 27(a). Choose an integer $R>2+(C+2+2b)/\min(2,b)$. Outside the two windows $[d_i-R,d_i+R]$ about $d_1,d_2$, the allowed action pairs are $BF,FK,KB$ from low to high. Indeed each excluded action costs more than $C$ by the linear gaps of Lemma 14, with the single middle rank $d_0$ handled by its gap $b\lfloor\lambda\rfloor-2\mu$. On each residue modulo $L$ advance past $n_0,n_3$ until that gap exceeds $C$, the windows fit, and at least $\lfloor qC\rfloor+1$ ordinary middle ranks on each strict side of $d_0$ adjoin it. These conditions are affine inequalities of positive eventual slope on the class and persist. With no central openings, the opening imbalance belongs to $q^{-1}\mathbb Z$. A nonzero imbalance would cost more than $C$ on one side. Thus the total low and high opening counts obey $P=gH$, and $R_z=0$.
2. Enumerate both window words. Outside the windows sort the three ordinary intervals as in the periodicity proof. Write $M$ for the ordinary middle length, $U$ and $Q$ for its and the high interval's respective check-call counts. The anchor values $w_1,w_2$ at $d_1,d_2$ belong to $q^{-1}\mathbb Z$ and have absolute value at most $C+2+2b$. Indeed the nearest strict ranks on the betting and checking sides each have wrong-sign cost at most $C$, and one step changes $w$ by at most $2+2b$. Enumerate this finite lattice interval for both anchors. The equations are
   ```math
   w_1=(b+2)U+bQ-2M+c_1,\qquad w_2=b(Q-U)+c_2 .
   ```
   The constants $c_i$ are computed from the window letters alone: add $b$ for each $K$ strictly above its anchor, $-b$ for each $K$ strictly below, and $-2$ for each $F$ strictly above, across both windows. For the ordinary intervals, all low calls and all high folds are absent, giving exactly the terms displayed. This invertible system determines $U,Q$. The high opening count is the high ordinary length minus $Q$, plus openings in the upper window. Subtract the lower window's openings from $gH$ to obtain the low ordinary bets. These counts determine all six sorted runs.
3. Check integrality at one representative. With one period shift the runs grow by $L$ times $(a,h-a,g-h,k-g,e-k,1-e)$ as defined in the periodicity proof, all positive integers. Integrality therefore persists or fails throughout the class. For each integral template, compute a cutoff from which the six run lengths are positive and the four runs adjacent to the windows are long enough to have the correct signs of $w$. Explicitly let $B=C+(R+2)(2+2b)$ and require those runs to have length at least $3+\lceil(B+2+2b)/\min(2,2b)\rceil$. The anchors and the bounded increments bound $|w|$ by $B$ at the first adjacent rank. From the lower window the adjacent $F$ ramps change by 2 per step and from the upper window the $K$ ramps by $2b$ in magnitude. They acquire the required sign with margin greater than one transition increment before reaching their far ends. This covers both outer $B$ plateaus and the middle $FK$ switch. Each condition is an explicit linear inequality. Take the maximum cutoff over the finite list.
4. Beyond that cutoff the costs in each window and in the bounded parts of its ramps are fixed. The anchors, fractional boundary choices and cardwise gaps there are unchanged by a period shift; all remaining regrets vanish. Evaluate every integral template once and take the least loss. All templates are legal there, and the budget and sorting guarantee inclusion of a minimizer. On the finite prefix compute $M_n$ and the maximum pure guarantee directly, for example by enumerating the $3^n$ first-player plans and summing the two negative response changes at each rank. The source's integer dynamic program can replace that enumeration. Recording the last disagreement yields the least onset. [Source, Lemma 14, Theorem 27(a) and §11](https://zenodo.org/records/24950569)

The answer depends on the bet even for the first player. At bet 3, source Table 1 gives a pure optimum on three cards but eventual zero loss only on residues $1,53\pmod{100}$. Thus the constant on the class of 3 fails on its first deck. The general first-player procedure here is a mathematical algorithm. The accompanying first-player implementation specializes to bet two. A direct expression for all cutoffs in terms of $p,q$ remains open. [Source, Table 1](https://zenodo.org/records/24950569)
