# Where logarithmic poker loss goes during a cusp excursion

**Research draft, 9 December 2026.** Fix an irrational bet $b>0$ and put $\alpha=b/(b+2)$. Let $Y_n=W_1(n)/n^{2/3}$ for the first player's loss in either the two-player von Neumann or the two-player Kuhn game. The statements about the limiting distribution at finite lattices below use the von Neumann game only.

For $R=e^t$ let $q\le R<Q$ be consecutive continued-fraction denominators of $\alpha$ and put
```math
d(t)=\min(\log(R/q),\log(Q/R)),\qquad u(t)=t-\tfrac14\log(qQ).
```
A large $d$ places the lattice deep in the cusp. In the early portion of such a visit, with $u$ large and negative, normalized loss concentrates at **zero**. In the late portion, with $u$ large and positive, it escapes to **infinity**. This distinction determines tightness even for a subsequence ending partway through a large excursion.

**Tightness criterion for both games.** For any sequence $T_j\to\infty$, the logarithmically weighted loss laws through $\lfloor e^{3T_j}\rfloor$ are tight on $[0,\infty)$ exactly when
```math
\lim_{A\to\infty}\limsup_{j\to\infty}
\frac1{T_j}\big|\{0\le t\le T_j:\ d(t)>A,\ u(t)>0\}\big|=0. \tag{1}
```
Here vertical bars denote time length. The condition uses only the convergent denominators. For Kuhn poker this also gives failure of an ordinary probability limit for **every** irrational bet with unbounded partial quotients. For bounded partial quotients its ordinary and logarithmic laws are tight; their exact distributions are a separate question.

**Logarithmic cluster laws in von Neumann poker.** Give $[0,\infty]$ its one-point compactification. Pass to a subsequence on which the lattice occupation measures converge vaguely to $\rho$ and the early and late fractions below have limits for each positive integer $A$. Set
```math
m_\pm=\lim_{A\to\infty}\lim_{j\to\infty}\frac1{T_j}
\big|\{0\le t\le T_j:\ d(t)>A,\ \pm u(t)>0\}\big|.
```
Then $|\rho|+m_-+m_+=1$ and the logarithmic loss law converges on the compactification to
```math
\int_X\mu_\Lambda\,d\rho(\Lambda)+m_-\delta_0+m_+\delta_\infty . \tag{2}
```
Here $\mu_\Lambda$ is the uniform-translate minimum law from the [finite-lattice transfer theorem](haar_logarithmic_law.md). Every sequence admits such an extraction. In particular (2) accounts for the entire loss of lattice mass in a vague limit.

## 1. Ordinary prefixes at the two ends of a deep excursion

Write $N=\lfloor R^3\rfloor$, take $\epsilon N\le n\le N$ with fixed $0<\epsilon<1$, and let $p/q$ be the convergent of denominator $q$. In either game the center of the minimizing integer is $h_n=c_b(n-\theta)$ with $c_b>0$ fixed ($\theta=1/2$ or $1$). The finite-game estimates used below are the [von Neumann cost and determinant lemmas](../../papers/diophantine-distributions/poker_diophantine_distribution.tex) and the [Kuhn two-sided estimate and determinant inequality](../kuhn/exact-growth.md).

**Early visits.** Choose $H$ to be the nearest multiple of $q$ to $h_n$, and approximate $\alpha H$ by $pH/q$. Then $|H-h_n|\le q/2$ and $|\alpha H-pH/q|\ll_b N/(qQ)$, because $|q\alpha-p|<1/Q$. If $d\to\infty$ and $u\to-\infty$, this error tends to zero: $N/(qQ)\le R^4/(RqQ)$. In von Neumann poker the candidate is admissible for all sufficiently large such visits: its discrepancy tends to zero, its counts are positive, and their sum is $2(n-1/2)/(b+4)+O_b(q+1)<n$. The upper cost bound then gives the following estimate, also immediate from the Kuhn comparison:
```math
Y_n\ll_{b,\epsilon} R^{-2}+(q/R)^2+R^4/(qQ).
```
Thus the ordinary prefix law $P_N$ tends to $\delta_0$ under these two limits. The discarded fraction is at most $\epsilon+o(1)$, and $\epsilon$ is arbitrary.

**Late visits.** For fixed $M$, if $Y_n\le M$ the determinant estimate in either game yields
```math
\|(q\alpha-p)h_n\|\le C_{b,M,\epsilon}(q/R+R/Q)=:\eta .
```
The phase step has magnitude comparable to $1/Q$, since $1/(q+Q)<|q\alpha-p|<1/Q$. On at most $N$ consecutive ranks of the deck-size variable, there are $O_b(1+N/Q)$ unit intervals of phase traversed. In each, its portion within $\eta$ of an integer contains $O_b(1+\eta Q)$ samples (use the two end pieces). Consequently the fraction of eligible deck sizes in the truncated prefix is at most
```math
O_{b,M,\epsilon}\big(N^{-1}+Q^{-1}+q/R+R/Q+qQ/R^4+R^{-2}\big).
```
This tends to zero whenever $d\to\infty$ and $u\to+\infty$, even when the phase does not make a full turn. Removing the truncation proves $P_N\to\delta_\infty$ on the compactification.

For unbounded partial quotients take $R=(qQ^2)^{1/3}$ along $Q/q\to\infty$. Both late-visit conditions hold. At $R=q$, the convergent-block bound $W_1(n)\ll_b1+q^2+n/q$ keeps $Y_n$ bounded uniformly on every truncated prefix. Hence these latter prefixes are tight, while the former escape. This proves the stated ordinary nonconvergence for Kuhn. The von Neumann analogue was already established in the main manuscript.

## 2. Transfer to logarithmic time

The summation-by-parts identity in the [transfer proof, §3](haar_logarithmic_law.md#3-recovering-the-logarithmic-weights) identifies logarithmic averages with $T^{-1}\int_0^T P_{\lfloor e^{3t}\rfloor}\,dt$ up to $O(1/T)$ for a bounded test, in either game. Three bounds suffice to pass from §1 to these averages.

1. On $d(t)\le A$, either $q$ or $Q$ lies within factor $e^A$ of $R$. Use that denominator in the convergent-block upper bound on $[\epsilon N,N]$. The resulting $Y_n$ are bounded by a constant depending only on $b,A,\epsilon$ for all sufficiently large times. Thus the ordinary laws on this whole time region are uniformly tight.
2. For fixed $B$, the transition strip $d>A$, $|u|\le B$ has upper time fraction at most $B/A$ in the limit $T\to\infty$. Each traversed denominator interval reaching depth $A$ has length at least $2A$, except for a possible incomplete terminal interval in the count. There are at most $T/(2A)+1$ such intervals, each contributing at most $2B$. This estimate holds for every subsequence.
3. For any test continuous on $[0,\infty]$, the approximation of its ordinary mean by its appropriate endpoint value is uniform to any specified accuracy once both $d$ and $|u|$ exceed a sufficiently large constant and time is sufficiently large. Otherwise a sequence violating §1 could be extracted. First choose this constant $B$, then use a depth cutoff $A\gg B$ so the transition strip in item 2 contributes arbitrarily little.

These observations establish (1). In detail, along a subsequence realizing limits of the late fractions at integer depths, the mass at infinity of any compactified loss limit is $m_+$. On bounded depth use item 1 with continuous tail cutoffs and then send the tail threshold to infinity. On deep times use items 2 and 3, taking $A\to\infty$ for each desired endpoint accuracy. Extracting a subsequence for the limsup (diagonally with increasing depths if (1) fails) gives both directions of the criterion.

For (2), let $\Lambda_t=\operatorname{diag}(e^{-t},e^t)L_\alpha$ as in the transfer theorem. Its shortest nonzero vector length satisfies $\operatorname{sys}(\Lambda_t)\asymp e^{-d(t)}$ with absolute constants. The convergent vector gives the upper bound. At $R=q$ the current and previous convergent form a basis of uniformly bounded norm and determinant of absolute value one, giving a uniform lower bound for the systole. The same is true at $Q$. Diagonal scaling from the nearer endpoint gives the lower estimate. Thus bounded depth is relatively compact, and increasing depth tends uniformly to the cusp.

With a continuous compactly supported lattice cutoff $\chi$, the finite-lattice transfer proof yields
```math
\lim_j\frac1{T_j}\int_0^{T_j}\chi(\Lambda_t)P_{\lfloor e^{3t}\rfloor}(f)\,dt
=\int_X \chi(\Lambda)\nu_\Lambda(f)\,d\rho(\Lambda)
```
for continuous compactified loss tests $f$. Indeed, $\rho$ is finite and flow-invariant by translation of time. Resonant lattices have zero mass by the vertical-dual-length argument. On the compact support, the closed sets of limits of bad visits shrink to resonant lattices, as in §2 of the transfer proof. The compact-set inequality for vague convergence suffices. Here $\nu$ is the ordinary-prefix scale average of $\mu$.

Take cutoffs equal to one for $d\le A$ and zero for $d\ge A+C$, using the systole comparison and a fixed transition width $C$. More precisely these are continuous functions of the systole with those two implications. The intermediate shell has limiting upper fraction tending to zero as $A\to\infty$: for each fixed $A$ it lies in a compact closed systole annulus, and the finite measure $\rho$ of such annuli tends to zero. This identifies the finite-lattice mass as $|\rho|$, and items 2–3 identify the two residual contributions as $m_-f(0)$ and $m_+f(\infty)$. Invariance and Fubini give $\int\nu_\Lambda\,d\rho=\int\mu_\Lambda\,d\rho$, proving (2).

## 3. A degeneracy of the mixture map

At any fixed von Neumann bet the cost $F_b(x,y)$ is even in $x$. Reflection $S(x,y)=(-x,y)$ therefore preserves the translate law: $\mu_{S\Lambda}=\mu_\Lambda$. There are distinct invariant **periodic-orbit probabilities** with the same mixture. Take the lattice obtained from $(z,z')$ for $z\in\mathbb Z[\sqrt3]$ and its conjugate $z'$, scaled to covolume one. Multiplication by $2+\sqrt3$ makes its diagonal orbit periodic, as is its reflected orbit. If the orbits coincided, a diagonal matrix of determinant $-1$ with diagonal entries $-r,1/r$ for some $r>0$ would preserve the original lattice. Its image of the embedding of 1 would be the embedding of an element of norm $-1$. The equation $a^2-3b^2=-1$ is impossible modulo 3. Thus the periodic orbits are distinct, while reflection, which commutes with the flow, identifies their mixtures. This answers injectivity on the space of invariant measures. Section 6 realizes the two distinct reflected orbit measures along a single bet.

## 4. Kuhn counterexamples even with bounded partial quotients

There are quadratic irrational bets with no ordinary limiting Kuhn loss distribution. There is also a single bounded-type bet with **no logarithmically weighted Kuhn loss distribution**, even though its normalized loss sequence is bounded. Both assertions follow from the separation estimates without identifying the exact finite-lattice Kuhn law.

Work on the compact bet interval $I=[1,2]$. The comparison constants in the Kuhn bounds used in §1 can be chosen uniformly there. In the [localization proof](../kuhn/irrational-loss.md), the two distances between consecutive limiting thresholds have positive minima, the excluded-action slopes are bounded below, and the one-step payoff changes are bounded above on $I$. The count equations divide only by $b$ and $1+b$. In the [upper construction](../kuhn/exact-growth.md), each linear block proportion and the slack between adjacent boundaries have positive minima on $I$. The convergent grid and determinant inequalities then have uniform constants, since the center slope $2/((1+b)(2+b))$ is bounded above and away from zero.

Fix a continuous cutoff $f$ equal to 1 on $[0,M]$, linear down to zero at $M+1$, and zero thereafter. Choose $M$ so large that $P_N(f)\ge 3/4-o(1)$ whenever $R=N^{1/3}$ is within a factor of 2 of a convergent denominator, uniformly on $I$. This follows by bounding $Y_n$ on $N/4\le n\le N$ with the convergent-block bound. Next, the late-visit counting estimate in §1, truncated at $N/16$, gives $P_N(f)\le1/4$ for all sufficiently large times with $d>A$ and $u>A$, for some fixed $A$ depending only on $I,M$. The terms $q/R,R/Q$ are bounded by $e^{-A}$ and $qQ/R^4=e^{-4u}$.

Choose a fixed integer $K$ with $\log K>16A+8$. For any continued fraction using digits at most $K$, we have $u\to+\infty$ since $q\le R<Q\le(K+1)q$ and $q\to\infty$. In an interval with next digit $K$ the ratio $Q/q\ge K$, so at its logarithmic midpoint $d>A$. For each quadratic irrational $\alpha=[0;2,2,\overline K]$ the bet $2\alpha/(1-\alpha)$ lies in $I$. The prefixes at $R=q$ and at the midpoints of its denominator intervals therefore have separated averages of the same continuous $f$. This proves ordinary nonconvergence for all sufficiently large integer $K$ in this family.

For the logarithmic example, start with $[0;2,2,\ldots]$ and alternate long blocks of digits 1 and $K$. Choose the length of the $j$-th block so the logarithmic time before it is at most $1/j$ of its terminal time. This is possible since consecutive denominator pairs grow at least at the Fibonacci rate. During a block of 1s the ratio $Q/q\le2$, so every late ordinary mean there exceeds $3/4-o(1)$. During a block of $K$s, the shallow portion $d\le A$ takes at most $2A/\log K<1/8$ of each complete interval. On its complement the ordinary means are at most $1/4$, so their time average on the block is at most $3/8+o(1)$. The time before the last block has vanishing relative length. Summation by parts as in §2 transfers the two separated subsequences to logarithmic deck averages of $f$. Exact Kuhn cluster distributions, including whether every bounded-type bet fails to have an ordinary law, remain open.

## 5. Explicit escaping and tight subsequences in both games

The same endpoint estimates yield examples without any assumption about the compact-lattice Kuhn law. Choose continued-fraction digits so that $q_{k+1}\asymp q_k^2$ eventually, for example take the next digit equal to $q_k$. Then $u(t)\ge(\log q_k)/4-O(1)$ throughout each late denominator interval. For fixed $A$ the length with $d\le A$ is at most $2A$ per interval. The number of intervals up to time $T$ is $O(\log(T+2))$ because the logarithms of the denominators grow geometrically. Thus almost all elapsed time is late and deep, and the **whole** logarithmic sequence converges to $\delta_\infty$ on the compactification in both games. The irrationality exponent of this bet is 3.

For a different example, choose digits so that $\log q_k/\log q_{k+1}\to0$, which is possible recursively. Fix $0<c\le1$ and stop at $T_k=c\log q_{k+1}$. The elapsed time before $\log q_k$ is $o(T_k)$. Within the last interval remove bounded-width neighborhoods of both endpoints and its dividing point $\tfrac14\log(q_kq_{k+1})$. Their relative lengths vanish, and §1 applies uniformly after the widths tend to infinity. Thus in both games the logarithmic limit along these stopping times is
```math
w_c\delta_0+(1-w_c)\delta_\infty,\qquad w_c=\min(1,1/(4c)).
```
In particular, complete escape of lattice mass is compatible with a tight loss subsequence tending to zero and, for the same bet, with a subsequence having three quarters of its mass at infinity.

## 6. A single bet with convergent log loss and nonconvergent lattice occupation

The reflection degeneracy in §3 can occur **within the cluster set of one prescribed orbit**. Construct $\alpha=[0;a_1,a_2,\ldots]$ by concatenating blocks $(1,2)^{L_j}$, with a single separating digit 2 between blocks, and take $b=2\alpha/(1-\alpha)$. Choose $L_j=2^{2^j}$ so each block eventually dominates all preceding digits. For this bounded-type bet, the von Neumann logarithmic loss has a probability limit even though the lattice occupation measures do not converge.

Use the exact continued-fraction cross section in [the bounded-type proof, equations (11)–(14)](bounded_type_logarithmic_laws.md#exact-continued-fraction-cross-section). Just before a digit 1 in a two-sided repeating $(1,2)$ pattern, the forward and backward parameters are $x=(1+\sqrt3)/2$ and $y=(\sqrt3-1)/2$. Apart from the parity reflection the cross-section lattice has columns $(1,1/\sqrt3)$ and $(y,-x/\sqrt3)$. It is the embedding $(z,z'/\sqrt3)$ for $z\in M=\mathbb Z+\mathbb Zy$. The two consecutive denominator time intervals traverse one period $\log(2+\sqrt3)$: their ratios are $1+y$ and $2+1/(1+y)$, with product $2+\sqrt3$. Equivalently multiplication by this unit preserves $M$, sending the basis $(1,y)$ to $(3+2y,1+y)$.

This periodic orbit and its reflection are distinct. A coincidence would give a diagonal automorphism with entries $-r,1/r$ preserving the lattice as in §3. Its first entry would belong to $\mathbb Q(\sqrt3)$ by its action on 1, would be an algebraic integer by its integral lattice matrix, and would have conjugate $1/r$. The ring of integers is $\mathbb Z[\sqrt3]$, where norm $-1$ is impossible modulo 3. Parity stays fixed at successive pair starts in each block and flips between block starts because of the single separator.

For precision, fix a continuous test on the compact orbit closure and a margin of $M_0$ digits. On pairs at least $M_0$ digits inside a block, the two cross-section parameters and both return times differ from the two-sided periodic ones by $O(\theta^{M_0})$ with some $0<\theta<1$. This follows by agreeing continued-fraction cylinders in both directions, exactly as in the cited shadowing proof. Uniform continuity therefore makes the time integral over a pair arbitrarily close, as $M_0\to\infty$, to the period integral of that parity. At the end of a block the times of all preceding blocks and of its two margins are negligible. The two subsequences of lattice occupation measures therefore converge to the two distinct periodic-orbit probabilities.

For the poker test $\Lambda\mapsto\mu_\Lambda(f)$, the two period averages coincide by reflection for every continuous $f$. Up to **any** terminal time, discard at most $O(M_0)$ digit intervals per block boundary and one incomplete pair. For fixed $M_0$ their total fraction tends to zero, since the block lengths tend to infinity and all return times are bounded above and away from zero. The remaining pairs all approximate the same time average, for either parity. Letting $M_0\to\infty$ proves convergence of the full cost-law average. The bounded-type transfer theorem then proves convergence of the full logarithmic deck law. This gives an explicit failure of necessity for convergence of the lattice occupations themselves.
