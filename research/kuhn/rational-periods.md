# Rational bets in finite Kuhn poker

**Research draft, 9 December 2026.** We use the two-player, one-card Kuhn game with ante one, distinct ranks dealt without replacement, and fixed bet $b\gt 0$ available to either player. Write $W_1=n(n-1)(V-V_1)$ and $W_2=n(n-1)(V_2-V)$, where only the indicated player is required to use a pure strategy. Payoffs and regrets below are summed over the ordered deals. The conjectures, period definitions and bet-two predictions are due to Kulhia and Kuikanmäki. [Source, §10, Conjectures 28–29 and Table 5](https://zenodo.org/records/24950569)

**Theorem.** At each positive rational bet, $W_1$ is eventually constant on each residue class modulo the source's $L(b)$. On each class modulo the source's $D_2(b)$, $W_2$ is eventually affine in $n$. It is eventually zero on the class of 1 and has strictly positive slope on every other class. These moduli suffice. No minimality of the periods or sharp onset is required.

At bet two the eventual answers are as follows. The two middle columns give the first player's two possible losses at a fixed residue modulo six.

| $r=n\bmod 6$ | $W_1$ if $n\equiv r\pmod{12}$ | $W_1$ if $n\equiv r+6\pmod{12}$ | $W_2$ |
| --- | --- | --- | --- |
| 0 | $2/3$ | $5/3$ | $n/6-2/3$ |
| 1 | 0 | 0 | 0 |
| 2 | $1/3$ | $4/3$ | $n/6+4/3$ |
| 3 | 0 | 2 | $n/3-1$ |
| 4 | 1 | 0 | $n/2+1$ |
| 5 | $2/3$ | $2/3$ | $n/3-1/3$ |

The source computed the bet-two rows through 72 cards and proved the bet-one formulas in §5. Section 4 obtains the bet-two coefficients by optimizing over finite sets proved sufficient for all large decks. Testing a few periods alone would leave open whether a different strategy eventually wins.

## 1. The two equilibrium strategies used in the proof

Put $m=n-1$. Use the continuous thresholds and finite counts

```math
g=\frac b{2+b},\quad h=\frac{g}{1+b},\quad k=\frac b{1+b},\quad
e=2k-g,\quad a=g(1-e),\qquad
\mu=hm,\quad \nu=(1-k)m,\quad \lambda=\mu+\nu=(1-g)m .
```

Here $0\lt a\lt h\lt g\lt k\lt e\lt 1$, $k-g=e-k=h$, and $g-h=bh$. The source's $L$ is the least common denominator of $a,h,g,k,e$, and $D_2$ that of $h,1-k$. Let $d_1=1+\lfloor\mu\rfloor$, $d_2=n-\lfloor\nu\rfloor$, $d_0=n-\lfloor\lambda\rfloor$. For large $n$ the optimal strategy $y_\star$ for Player 2 calls with the top $\lambda$ cards, and after a check bets with the lowest $\mu$ and highest $\nu$ cards. Fractional cards use the corresponding fractional probabilities. Player 1's actions by rank are $B$ (bet), $F$ (check-fold), $K$ (check-call). [Source, Theorem 2 and Lemmas 1 and 14](https://zenodo.org/records/24950569)

We also use the source's optimal mixed strategy $x^\circ$ from Lemma 26. It mixes $B,F$ on ranks up to $d_1$, mixes $K,F$ strictly between $d_1,d_2$, plays $K$ at $d_2$, and mixes $B,K$ above $d_2$. The probabilities are constant in each of the three mixing regions. The probabilities of $B,K,B$, respectively, converge there to $2/(2+b),1/(1+b),2/(2+b)$. Thus both actions in each pair have probability bounded below by a positive constant depending only on the bet. [Source, Lemma 26](https://zenodo.org/records/24950569)

For a pure plan $x$, the two changes in Player 1's payoff at an opponent card $d$, from calling his opening or betting after his check, are
$z(d)=bB^+(d)-(2+b)B^-(d)$ and $w(d)=b(K^+(d)-K^-(d))-2F^+(d)$. Superscripts count ranks strictly above or below $d$. The loss of $x$ is exactly $S+R_z+R_w$. Here $S$ is his cardwise regret against $y_\star$, and $R_z,R_w$ are the opponent's gains from deviating from $y_\star$ in the two branches. All contributions are nonnegative. The increments satisfy

```math
z(d+1)-z(d)=-(2+b)B(d)-bB(d+1),\qquad
w(d+1)-w(d)=2F(d+1)-b(K(d)+K(d+1)).
```

The notation on the right denotes action indicators. [Payoff decomposition and localization](irrational-loss.md#1-the-cost-of-a-bluffvalue-bet-mismatch)

## 2. Player 1, eventual periodicity

Fix a rational $b$. Source Theorem 27(a) gives a constant $C_b$ bounding the loss of an optimal pure plan on all large decks. We show that its minimum is the least of a fixed finite list on each residue class modulo $L$.

**Localize the exceptions.** Take such a plan. There is a fixed integer $R=R(b,C_b)$ for which all ranks outside the two windows $[d_i-R,d_i+R]$, $i=1,2$, permit only the following actions in this plan, proceeding from low to high:

| Bulk interval | Possible actions |
| --- | --- |
| Below the first window | $B,F$ |
| Between the windows | $F,K$ |
| Above the second window | $K,B$ |

Indeed, the cost in $S$ of $K$ below $d_1$, of $B$ strictly between $d_1,d_2$, and of $F$ above $d_2$ grows at least linearly in the distance to the nearest relevant boundary, up to a bet-dependent additive constant. At $d_0$ the middle bet has cost of order $n$. The formulas are in Lemma 14 and in the earlier Kuhn loss note. A single cost exceeding $C_b$ is impossible. All listed bulk actions cost zero in $S$. [Explicit card costs](irrational-loss.md#2-how-post-check-play-restricts-the-number-of-high-bets)

Write $P,H$ for the opening counts strictly below and above $d_0$. The central interval has no openings, and spans order $n$ ranks on both sides of $d_0$. The gain $R_z$ is therefore at least a positive constant times $n|bH-(2+b)P|$. This imbalance is in a fixed rational lattice. Bounded loss forces $bH=(2+b)P$ exactly for all large $n$. Now $z$ vanishes through the center and is nonincreasing. Its signs agree with the reference calls at every rank, so $R_z=0$.

**Sort the three bulk intervals.** Keep both window words and each bulk's action counts. In increasing rank order put the six bulk runs in the order $BF$, $FK$, $KB$, respectively. This only improves the guarantee. In the low interval moving $F$ to the right across $B$ weakly reduces $w$ at both affected ranks. In the middle, moving $F$ to the left across $K$ weakly increases $w$ at both. In the high interval moving $K$ to the left across $B$ weakly reduces $w$ at both. These signs follow by inspecting the two terms in the definition of $w$ for the transposed pair. Other ranks keep their $w$. The reference opponent bets after a check in the low and high bulks and checks in the middle, giving the required direction for $R_w$. The zero opening imbalance and $S$ are preserved. At least one minimizer has this sorted form.

**Record the counts.** Uniformly for these minimizers, the six run lengths differ by $O_b(1)$ from $m$ times
```math
a,\quad h-a,\quad g-h,\quad k-g,\quad e-k,\quad 1-e .
```
Here is how the count bounds enter. The earlier localization proof applies to bounded loss, independently of rationality. It gives $H=(1-e)m+O_b(1)$ and gives $hm+O_b(1)$ check-calls in each of the strict middle and high regions. Removing the window ranks changes these statements by $O_b(1)$. The exact opening balance fixes $P=gH$, and subtracting from the lengths of the bulk intervals gives the other counts. The two opposite prescribed actions on either side of each boundary, together with bounded increments of $w$, give $w(d_1),w(d_2)=O_b(1)$ as in that proof. [Localization proof, §2](irrational-loss.md#2-how-post-check-play-restricts-the-number-of-high-bets)

On one class modulo $L$, the bounded differences from the six predicted lengths belong to fixed translates of the integers. These six offsets and two finite window words thus give only finitely many possibilities. Retain the possibilities occurring for minimizing plans on sufficiently large decks. Every retained set of data defines a feasible plan on all sufficiently large decks in that class. In fact increasing $n$ by $L$ adds $L$ times the six displayed numbers to the respective runs, matches the shifts of $d_1,d_2$ exactly, and preserves opening balance. Every run has strictly positive limiting proportion, so the same description also works backwards down to a sufficiently large common cutoff.

**The cost of fixed data is constant.** Within the windows each card's loss against $y_\star$ is independent of the period shift. This follows from the local payoff gaps in source Lemma 14, which use only the offsets and the fractional parts of $\mu,\nu$. At each fixed window rank, $w$ is also invariant. The added check-calls have size $hL$ in each of the middle and high runs. At the lower window their combined contribution $2bhL$ cancels the added middle folds $2(g-h)L$. At the upper window their contributions cancel each other. The endpoint probabilities are fixed on the class.

Only a bounded distance into the adjacent bulks can contribute to $R_w$. In the long $F$ runs adjacent to the lower window the forward increment is $2$. In the long $K$ runs adjacent to the upper window it is $-2b$. Starting with bounded window values, each run acquires the reference sign in a bounded number of steps as one moves into the bulk from its boundary. The low $B$ plateau and the high $B$ plateau then have the betting sign. At the middle switch from $F$ to $K$, both sides have positive values of order $n$ and the single increment is bounded. This also proves the assertion for fixed data transferred to a different deck in the class. Thus every contribution comes from fixed windows and a fixed number of neighboring ranks. Taking the minimum over the finite list proves Conjecture 28.

## 3. Player 2, eventual affinity and positive slopes

**Reduce arbitrary pure replies.** There is a minimizing pure strategy specified by three counts $(C,l,v)$. It calls an opening with the top $C$ ranks and bets after a check with the bottom $l$ and top $v$ ranks. To see this, first move all calls to the top. For fixed $C$, this minimizes the opening payoff rank by rank, since a call above the opener is preferable to a call at the same rank, which is preferable to a call below it in the payoff formula with the equal-rank deal excluded.

For the betting set fix its size $\tau$ and let $A(c)$ count its ranks below $c$. Relative to the checked showdown, the largest payoff from either check action at $c$ is
```math
\max\{-2A(c),\ b(A(c)+A(c+1)-\tau)\}.
```
If $\tau=0$ there is nothing to move. Otherwise put $i=\lfloor b\tau/(2+2b)\rfloor$ and keep the $(i+1)$-st betting card at rank $t$. Move the preceding $i$ bets to the bottom and the remaining $\tau-i-1$ to the top. At $c\lt t$ the maximum is $-2A(c)$: for $A(c)\le i-1$ this holds even on a betting card, and for $A(c)=i$ there is no bet before $t$ at that count. Moving earlier bets down increases $A(c)$. At $c\gt t$, $A(c)\ge i+1$ and the second term dominates. Moving later bets up decreases both counts in that term. The pivot rank keeps its payoff.

Between the two extreme blocks the payoffs relative to showdown are $A=-2i$ before the pivot, $B=b(2i+2-\tau)$ after it and $\max(A,B-b)$ at it. The pivot payoff lies between $A$ and $B$. Sliding it to the top block if $A\le B$, or to the bottom block otherwise, weakly improves every rank for Player 2. The resulting pure strategy has $l=i$ or $i+1$, $v=\tau-l$. Moving the betting set leaves the opening payoff fixed. This proves the reduction for every positive bet, including those for which the unit-bet rounding rule need not apply.

**Bound the offsets.** Write $E$ for the summed best payoff against a minimizing reduced strategy minus the summed mixed value. Source Theorem 27(b) gives $E=O_b(n)$. Against any strategy of Player 2, the sum of Player 1's cardwise regret from using $x^\circ$ instead of a best response is at most $E$ for such a minimizer, since $x^\circ$ guarantees the value. On each mixing region it bounds below the sum of the absolute payoff differences between the two mixed actions times the smaller of their probabilities. We use this observation twice.

At the lowest rank the difference $W_B-W_F$ is $2m-(2+b)C+O_b(1)$. At the highest rank $W_B-W_K=b(C-\tau)+O_b(1)$. Both differences have increments bounded by a constant depending only on $b$, by Lemma 1. A discrepancy of order $n$ at either end would therefore cost order $n^2$ over a fixed proportion of the corresponding mixing region. It follows that $C=\lambda+o(n)$ and $\tau=\lambda+o(n)$. Since $l=b\tau/(2+2b)+O(1)$, the low and high betting blocks have limiting lengths $hn$ and $(1-k)n$. The rescaled calling cutoff satisfies $(n-C)/n\to g$.

There are now intervals of length at least $c_b n$ at both ends within the appropriate mixing regions, entirely inside the low or high betting block and below or above the calling cutoff, respectively. Throughout the low interval the difference is exactly $2m-(2+b)C$. Throughout the high interval it is exactly $b(C-\tau)$. The same regret bound and the positive limiting mixing weights force both quantities to be $O_b(1)$. Hence all three offsets
```math
X=C-\lambda,\qquad A=l-\mu,\qquad B=v-\nu
```
are bounded independently of $n$. Here $\mu=b\lambda/(2+2b)$, and $\nu=\lambda-\mu$.

**Compute the eventual affine functions.** On a residue class modulo $D_2$, the offset triples of bounded size belong to a fixed finite set. Each feasible triple there gives a pure strategy on all large decks in the class, since all blocks and gaps grow linearly. One may include all bounded triples with integral counts even if some do not obey the pivot rounding rule. Every such strategy is feasible and at least one minimizing reduced strategy is included.

For each fixed triple the excess best payoff is eventually affine. Its slope is
```math
P(X,A,B)=h\max(0,-(2+b)X)
 +(k-h)\max(-2A,b(A-B))
 +(1-k)\max(bX,b(A+B)).
```
For clarity, compare with the best payoff against $y_\star$ at each rank. Changing the three counts by bounded amounts changes each action payoff by $O_b(1)$ uniformly in rank (with the offset bound fixed). Away from bounded neighborhoods of $d_1,d_2$, the excluded action in Lemma 14 has a larger deficit, as in §2. In the low region the two formerly tied actions change by $0,-(2+b)X$. In the middle their changes are $-2A,b(A-B)$ and in the high region they are $bX,b(A+B)$. Thus the three bulk differences are exactly the corresponding maxima. The lengths of these three intervals are affine on the class, with slopes $h,k-h,1-k$.

At each of the finitely many boundary offsets, the changes in the individual action payoffs relative to the same action against $y_\star$ are constant on the class. Indeed the two call profiles differ only near $d_0$ and the two bet profiles only near $d_1,d_2$. Their differences are fixed finite words translated with these boundaries, and the boundaries are widely separated. The original action gaps at those ranks are also constant on the class by Lemma 14. The change in the maximum is therefore constant. This proves exact affinity, including the intercept. The minimum over finitely many affine functions eventually selects the smallest slope, then the smallest intercept at that slope.

**Determine when a slope can vanish.** The regret relative to $x^\circ$ gives a lower bound on $P$ from each bulk. The absolute differences of the formerly tied actions there are $(2+b)|X|$, $|(2+b)A-bB|$, and $b|X-A-B|$. Each is weighted by its region's positive limiting proportion and the smaller of the corresponding positive action probabilities. All other regrets are nonnegative. Thus $P=0$ requires $X=0$, $A+B=0$, and $(2+b)A=bB$, hence $A=B=0$. This is feasible exactly when $\mu,\nu$ are integers, or $n\equiv1\pmod{D_2}$. There the reference $y_\star$ itself is pure and the excess vanishes. Every candidate on each other class has positive slope, so the finite minimum has positive slope as well. This proves Conjecture 29.

## 4. Exact bet-two certificates

The following reductions use bet two throughout. The [standard-library checker](check_rational_periods.py) enumerates the stated finite sets in exact arithmetic. Its two evaluation deck sizes serve as representatives of translating templates.

### The 12 first-player constants

We search first for witnesses of loss at most 2. The search below finds one on every class, so a minimizer also satisfies this bound eventually. For any plan of loss at most 2 on large decks, the only possible exceptions to the three admissible bulk pairs in §2 are at the four ordered ranks $d_1,d_1+1,d_2,d_2+1$. This follows from the explicit gaps in source Lemma 14. Put $\phi=\lbrace \mu\rbrace$, $\psi=\lbrace \nu\rbrace$. The only nonzero gaps at those four ranks are, respectively,

| Rank | Action and loss against the reference opponent |
| --- | --- |
| $d_1$ | $K$ costs $4\phi$ |
| $d_1+1$ | $B$ costs $2(1-\phi)$ |
| $d_2$ | $B$ costs $2(1-\psi)$ and $F$ costs $2\psi$ |
| $d_2+1$ | $F$ costs $2+6\psi$ |

Let $M=d_2-d_1-2$ be the ordinary middle length, and let $U,Q$ be the ordinary middle and high check-call counts (omit the four special ranks). The high opening count, including the two high special ranks, must be even, and half of it is the low opening count. The sorted bulk word is then determined by $U,Q$ and the four special letters $a_1,\dots,a_4$.

Both $|w(d_i)|\le6$ for a plan of loss at most 2. One neighbor is on the betting side and the other on the checking side, each wrong-sign cost is at most 2, and each increment has magnitude at most 4. With indicators $K_j,F_j$ for the special letters, the exact values are
```math
w(d_1)=4U+2Q-2M+2\sum_{j=2}^4(K_j-F_j),\qquad
w(d_2)=2(Q-U+K_4-K_1-K_2-F_4).
```
Consequently $|U-Q|\le6$ and $|Q-M/3|\le6$. For each four-letter word and each integer pair in this box the checker computes $S$ from the displayed costs. It discards violations of the budget, balance or boundary bounds. The remaining $R_w$ follows from the increment formula in §1 on twelve ranks to either side of each special pair. This is sufficient because the two anchors have absolute value at most 6, the changes across special letters have magnitude at most 4 per step, and the neighboring ordinary runs have slopes $2$ or $-4$. Once the correct signs are reached the remaining long runs contribute zero as in §2. The fractional choices at $d_1,d_2$ are included. The checker verifies the signs at the ends of each evaluated interval and that all six runs fit.

For each residue $r$ the representative $n=1200+r$ has all retained runs long enough. Under $n\mapsto n+12$, $M$ increases by 6, and both $U,Q$ increase by 2. The six lengths increase by their integral proportions from §2 and the computation is identical. Taking the least cost gives the two middle columns of the opening table. The checker also reconstructs a minimizing word and re-evaluates its full guarantee by rank on the representative deck and after adding one period. This supplies the promised upper witnesses as well as an exhaustive lower bound on the eventual minima.

### The six second-player affine functions

Now $h=1/6$, $k-h=1/2$, $1-k=1/3$. The limiting mixing probabilities in the low and high regions are $1/2$, and in the middle the check-call probability is $1/3$. The three-regret bound gives
```math
P\ \ge\ |X|/3+|4A-2B|/6+|X-A-B|/3 .
```
The checker finds a feasible slope at most $1/2$ on each class. Any triple with slope this small must satisfy $|X|\le3/2$, $|A+B|\le3$ and $|4A-2B|\le3$, hence $|A|\le3/2$, $|B|\le9/2$. Searching the slightly wider box $|X|\le2$, $|A|\le2$, $|B|\le5$ suffices. We enumerate its integral counts, minimize the explicit $P$, and compute the smallest intercept among all triples tied at that slope.

To evaluate an intercept, take $n=6000+r$ on class $r$ and sum the best of the three action payoffs directly by rank, subtract the mixed value in source Theorem 2 and subtract $nP$. The affine decomposition in §3 already holds for every triple in this box at these representatives. Indeed the opening payoff changes by at most 8, and either checking payoff by at most 14. Outside the 100-rank windows about $d_1,d_2$, the excluded action has deficit greater than 28 by the gaps in Lemma 14. The three shifted profiles have disjoint boundary neighborhoods, with all displaced ranks well inside their respective 100-rank windows about $d_0,d_1,d_2$. These inequalities persist along the residue class. Thus this evaluation determines the exact intercept. The checker additionally compares with the direct evaluation one period later. For example, on the class $n=6j$ the least slope is $1/6$, attained by $C=3j$, $l=j$, $v=2j$. The offsets are $(1/2,1/6,1/3)$ and the intercept is $-2/3$. The least affine functions on all six classes give the final column of the opening table.

These results prove the patterns in the source's Table 5 for all sufficiently large decks and establish the rational-bet conjectures with their stated moduli. The [sharp-onset sequel](sharp-onsets.md) proves the table from the first legal deck in each class and gives finite procedures for sharp onsets at all positive rational bets.
