# Several bids on finite hands

**Research draft, 9 December 2026.** The simultaneous and alternating games here have different payment rules. This note gives a finite polyhedral catalogue for arbitrary simultaneous bids, an effective eventual periodicity theorem for arbitrary rational opening bets without raises, and the zero-value region for fixed opening menus with optional raises. The source raises these questions in §§23.2 and 23.5. [Kulhia and Kuikanmäki, Chapters 10, 19 and 23](https://zenodo.org/records/24840890)

## Simultaneous bids, all good strategies

Let $a_1>\cdots>a_m>0$ be the available bids. There are $S$ independent equally likely hands for each player. With unequal bids the higher bidder wins the lower stake. Equal bids go to showdown for that stake, with tied hands paying zero. Strategies here are the conditional distributions $x_{si}$ of the bid given the hand. For any $m,S$ the following construction gives every good strategy exactly once as a function of its total bid frequencies. A finite union of closed polytopes describes the permitted totals. It also applies when the continuous cut points do not divide the hand count.

Start with $T_i\ge0$, $\sum_i T_i=S$, and the heights
```math
H_i=\sum_{j>i} a_j T_j-a_i\sum_{j<i}T_j+a_iT_i .
```
Process the hands from $s=S$ down to 1. At each hand take the unique $v$ solving $\sum_i(H_i-v)_+/a_i=1$ and assign
```math
x_{si}=(H_i-v)_+/a_i,\qquad H_i\gets H_i-2a_i x_{si}.
```
Retain $T$ exactly when the computed column sums are $T_i$ for all $i$. Every retained $T$ gives a good strategy and every good strategy arises this way.

To prove the assertion, consider an opponent using the same conditional distributions. The payoff of bid $i$ at hand $s$, summed over the opponent's hands, equals
```math
\sum_{j>i} a_j T_j-a_i\sum_{j<i}T_j
    +a_i\big(T_i-2\sum_{t>s}x_{ti}-x_{si}\big)=H_i-a_ix_{si}.
```
Symmetry and antisymmetry of the two players' payoffs imply value zero. A strategy is optimal exactly when it is a best reply to itself: its self-play payoff is zero and all attainable payoffs against it must then be at most zero. At each private hand any positive component must therefore attain the common maximum $v$, and every unused bid must have $H_i\le v$. These two requirements and normalization give precisely the formula above. Its level is unique since the positive-part sum decreases strictly on its positive range from infinity to zero. Updating the heights accounts for moving one hand down. Self-consistency gives both directions.

To obtain a catalogue as explicit polyhedra for input $a_1,\ldots,a_m,S$, partition the total simplex during the recursion. On a branch with active set $I$ use
```math
v=\frac{\sum_{i\in I}H_i/a_i-1}{\sum_{i\in I}1/a_i}.
```
Intersect the current polytope with $H_i\ge v$ on $I$ and $H_i\le v$ off $I$. These are linear inequalities because previous heights are affine functions on each piece. Where a bid is tied at zero probability both branch formulas agree. On the terminal pieces intersect with the linear column-sum equalities. This is a finite algorithm in $m-1$ variables, independent of $S$ in dimension. Good strategies for arbitrary menu sizes are thus parametrized explicitly for every finite hand count. A short closed-form residue description of the polytopes as $S$ varies would go further.

The [three-bid implementation](bid_catalogue.py) clips polygons in the triangle of $(T_1,T_2)$ with exact fractions. It keeps full-dimensional cells during the recursion because the level and assigned probabilities are continuous everywhere, so their closures cover all edges. At the last step it preserves point and segment solutions. For bids $(4,2,1)$ and $S=12$, the entire total set is the segment
```math
(110/21,52/21)\quad\text{to}\quad(38/7,20/7).
```
For $(3,2,1)$ and $S=3$ it is the single point $(5/3,1/3)$. The recursion reconstructs all hand-by-hand probabilities from these totals. [Source, Corollary 70 and the subsequent numerical examples](https://zenodo.org/records/24840890)

## Alternating opening bets, no raises

For every fixed finite menu of positive **rational** bets on $n$ distinct cards, the deck sizes admitting a pure equilibrium form an effectively computable eventually periodic set. The proof constructs a Presburger formula, using only addition, order and integer constants. Standard integer quantifier elimination gives a finite union of arithmetic progressions and a finite set in one variable. Its complexity can grow rapidly in the number of bets. [Ginsburg and Spanier, semilinear sets and Presburger formulas](https://msp.org/pjm/1966/16-2/pjm-v16-n2-p09-p.pdf)

For a pure defense move the calls against size $b_i$ to the top $C_i$ ranks. Moving a call up weakly decreases the return to that bet at every opening rank; the equal-card deal counts zero and lies between the two strict-rank effects. Apply this separately to all bets. Thus if a pure equilibrium exists, an optimal pure opening strategy can be paired with such a sorted *optimal* pure defense. With ranks $c=1,\ldots,n$ the absolute action scores are
```math
s_0(c)=2c-n-1,\qquad
s_i(c)=n-1+b_i\max(0,C_i-(n-c)-1)-(2+b_i)\min(n-c,C_i).
```
Each score is affine on each side of its calling cutoff. For use in quantifier elimination one can form the following finite disjunction.

1. Partition the integer ranks into ordered nonempty consecutive intervals with affine score branches fixed and the set of tied highest-scoring actions constant in each interval. Isolate the two valid ranks $n-C_i$ and $n-C_i+1$ as singleton intervals for every bet. There is a uniform finite bound on the number of intervals depending only on the menu: on each of at most $2m+1$ gaps between these singletons, each pair of affine scores has at most one crossing unless identical. For example $(2m+1)(2\binom{m+1}{2}+1)+2m$ suffices; the nonempty singleton count is at most $2m$. Guess the interval endpoints and the winning action subset in each interval. Checking endpoint equalities and strict or weak inequalities between affine scores enforces the claimed winner set on every integer rank of that interval.
2. For each interval introduce integer counts of how many ranks use each winning action. Set all other counts to zero, require nonnegativity and require their sum to be the interval length. Any such assignment is realizable. Within an interval of ties the defender conditions below need only these totals.
3. At each bet $b_i$, the change in the opener's total from a call at rank $d$ is $z_i(d)=b_i B_i^>(d)-(2+b_i)B_i^<(d)$, where $B_i$ counts assignments to this bet. This expression is nonincreasing in $d$. Require $z_i(n-C_i)\ge0$ when the last fold exists and $z_i(n-C_i+1)\le0$ when the first call exists. At isolated singletons the above and below counts are sums of whole interval counts. These are linear constraints. They make the sorted call sets a best reply and complete the equivalence.

Clearing the fixed rational denominators leaves a formula in Presburger arithmetic with $n$ free. In particular, for any supplied menu the residue set, a sufficient cutoff, and the least cutoff for its computed eventual pattern are decidable. The first player's separate optimality and numerical losses require additional information.

**An extra deck.** For the menu $\{1,16\}$ take nine cards. Bet 1 on ranks 1, 7, 8, 9 and check elsewhere. Call 1 on ranks 5 through 9 and call 16 only on rank 9. For the unit bet the two boundary counts are one bluff and three value bets, and the five calls give the single-bet equilibrium with summed value 7. For bet 16 the opening gain relative to check is nonpositive at each rank: the top rank always wins the original pot and the other ranks face the top caller. The unused size allows any best response by the defender. For this menu $K=32/243$, so $u=1/(1+K)=243/275$ and the modulus in Theorem 44(c) is divisible by 275. Nine is outside both sufficient classes. This positive-value example uses an off-path larger bet. [Source, Theorems 2 and 44(c)](https://zenodo.org/records/24840890)

## Opening menus with optional raises, the zero-value region

Suppose each player antes one, checking leads directly to showdown, the opener may choose any bet in a fixed nonempty menu with minimum $B$, and every opening can be folded to or called. Allow any finite further raise menu at which a player can always call or fold. For $S\ge2$ independent equiprobable ranks with ties paying zero, the mixed value is zero exactly when $B\ge2S-3$. On distinct ranks dealt without replacement it is zero exactly when $B\ge2S-4$. These inequalities characterize the existence of an all-check pure equilibrium. The value is strictly positive throughout the complementary region.

For sufficiency, let the opener always check and the responder only call with the top rank, never raising. For an opener below top, the gain over checking is greatest at the lowest rank. There, in units summed over responding hands, it is $2S-3-b$ with replacement and $2S-4-b$ without replacement for an opening size $b$. It is zero with the top rank. This follows by counting the folds, the equal-rank tie if present, and the single top call. Both strategies are best replies.

For necessity, checking guarantees exactly zero overall. If the value is zero, an optimal defending strategy must give the opener no improvements over checking at any individual rank. Holding top, the opener could bet and call any raise. A nonfold on a lower responding rank yields strictly more than checking, and no other outcome yields less, including a tie. Thus every lower responding hand must fold against every opening. With replacement the top hand also cannot fold to a top bettor. Now a lowest-rank bettor can fold to any raise and loses at most the initial bet beyond checking when facing top. Against every lower-than-top opponent the bet wins immediately. The same bottom-rank gain is therefore a lower bound, and it is positive for the smallest opening if its inequality fails. This argument covers the zero-value regime in models with combined features; their general positive values and continuous equilibria remain open.
