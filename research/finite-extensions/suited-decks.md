# Pure strategies with any positive bet and a fixed number of suits

**Research draft, 9 December 2026.** Fix $m\ge1$ suits, a bet $b>0$, and $n$ ranks with $N=mn$ physical cards. Write $\rho=1$ without replacement and $\rho=0$ with replacement. The large-deck pure-equilibrium criterion of Kulhia and Kuikanmäki's Theorem 34(ii) extends to every $0<b<1$. For rational bets the deck sizes are eventually periodic with the modulus in Corollary 35. For irrational bets the set is finite. For fixed $m,b$, only finitely many deck sizes can admit a pure equilibrium while failing condition (ii). [Source, Chapter 8 and §23.2](https://zenodo.org/records/24840890)

## Exact finite-deck tests for each player

Number the ranks upward. Write $M_i=m(n-i)$, $\psi_i=2M_i+m$ and $\phi_i=\psi_i-\rho$. For $0\le C\le N$, the symmetric upper-threshold response calls the top $C$ cards, sharing any fractional rank uniformly among its suits. Let $\Delta_C(i)$ be the opening gain against it and $U(C)=m\sum_i(\Delta_C(i))_+$. Source Theorem 33 states that the summed mixed value is $\min_C U(C)$. Its formulas are
```math
\Delta_C(i)=
\begin{cases}
\phi_i-(b+2)C & C\le M_i,\\
(m-\rho)(M_i+m-C)/m-bM_i & M_i\le C\le M_i+m,\\
b(C-\psi_i)& C\ge M_i+m .
\end{cases}
```

**Second player.** Fix an integer total number of calls $C$. Moving a call from a lower to a higher rank can only decrease every card's opening payoff. Indeed for a fixed opening card the changes due to a call are $b,-1,-(2+b)$ as the responding rank increases through its rank. The missing identical card has change zero without replacement, also between $b$ and $-(2+b)$. Relabeling suits simultaneously within a rank preserves the value. Thus a best pure defense always calls the top $C$ physical cards for some integer $C$. Sum the positive cardwise opening gains of this plan and minimize over the $N+1$ choices; this gives the exact pure concession and, by subtracting the mixed value, the second player's loss on every deck. Outside the partly calling rank use $\Delta_C(i)$. At that rank, if $j$ of its suits call, add $\rho(1-j/m)$ to $\Delta_C(i)$ for the $j$ calling suits and subtract $\rho j/m$ for the others. This follows from the omitted equal-card deal. With replacement the formula is simply $\min_{C\in\mathbb Z}U(C)$ on all decks.

**First player, pure optimality.** Fix any real minimizer $C_*$ of $U$. A pure optimal first player must be a best reply to this symmetric optimal opponent. He bets on every card of a positive-gain rank and none of a negative-gain rank. At most three ranks have zero gain: there is at most one zero on each strict outer branch, and at most one rank with $M_i<C_*<M_i+m$. The endpoint ranks can be assigned to the respective outer branches. On each zero choose an integer bet count from 0 to $m$. Within-rank permutations are equivalent when computing his guarantee. For each of at most $(m+1)^3$ choices compute its guarantee and compare with $\min U$. Equality for one is necessary and sufficient. This covers the source's extra small equilibria as well as the large-deck classes. Independently optimal pure strategies can be paired.

For completeness the first player's exact **loss** on a finite deck can also be computed without a search over suit labels. Fix his total bet count $T$, and let $u$ be the number strictly below the current rank $i$. Choosing $a$ bettors at the rank changes the guaranteed total by
```math
a\phi_i + a\min(0,E+\rho)+(m-a)\min(0,E),\qquad
E=b(T-u-a)-(b+2)u-a .
```
Indeed the no-call gain is $a\phi_i$ and the responder chooses the beneficial call separately on each physical card, by source Lemma 36. Update $u$ to $u+a$, taking the maximum over $0\le a\le m$ at each step with reachable final total $T$. Maximize the terminal value over $0\le T\le N$ and subtract it from the summed mixed value to obtain the first player's loss. This dynamic program also applies with rank-dependent multiplicities using the corresponding $m_i,\phi_i$.

## Eventual necessity and sufficiency

Every minimizer of $U$ satisfies $C/N\to c_*=2(b+2)/((b+1)(b+4))$. To check this, put $s=C/N$, $j=(n-i)/n$. After division by $N$, the positive gain differs uniformly by $O_b(1/n)$ from $\max(0,2j-(b+2)s,b(s-2j))$: the two outer branches differ from their limiting lines by $O_b(m)$ in chip units, and the middle branch covers a strip of width $1/n$ about $j=s$, where the same estimate follows by continuity and bounded slopes. The normalized sum $U/N^2$ therefore converges uniformly on $[0,1]$ to
```math
F(s)=(1-(b+2)s/2)_+^2+bs^2/4 .
```
Its unique minimizer is $c_*$. The same convergence holds for each sorted pure plan with $C$ physical calls, since on the sole partial rank the correction per suit is at most one. Every optimal pure call count therefore also approaches this fraction, even if its concession exceeds the mixed value.

The strict inequalities $0<c_*/2<c_*<(b+2)c_*/2<1$ separate the high betting boundary, the calling threshold, and the low betting boundary, expressed in the fraction of higher cards. Thus for large $n$ every mixed or pure minimizing calling threshold lies in a region where each card's opening gain is strictly negative by order $N$, including its partial rank. In that region pure and symmetric concessions agree exactly at integer counts. This proves the large-deck second-player criterion: she can play optimally without mixing precisely when the minimizer interval of $U$ contains an integer. For the forward direction use her sorted optimal pure plan; for the reverse direction take any integer mixed minimizer and assign its calls to the top cards.

Suppose now that both can play optimally in pure strategies. Take such an integer mixed minimizing $C$ and compare a pure optimal opening plan to its rank-symmetric upper threshold. From the strictly monotone outer branches and the negative central band, he bets the bottom $p$ and top $t$ cards after suit relabeling, with at most one partially betting rank at each end. Both tails have positive length of order $N$. Any two strategies that are separately optimal form an equilibrium, so the symmetric opponent is a best reply to this opening plan. On each of many central nonbetting ranks its change from calling is the same $bt-(b+2)p$. It calls on one side of its threshold and folds on the other, so this constant is zero. Comparing the betting and nonbetting cards on either side of the two ends gives exactly
```math
\psi(c_{p+1})-\rho\le (b+2)C\le\psi(c_p)-\rho,\qquad
\psi(c_{N-t+1})\le C\le\psi(c_{N-t}).
\tag{1}
```
Here $c_j$ denotes the $j$-th physical card in rank order. If an endpoint splits a rank, the two bounds at that end coincide. The balance forces rational $b$ because $p,t$ are positive integers and $t>p$.

Conversely assume $bt=(b+2)p$, $p,t\ge1$, $p+t<N$ and an integer $C$ satisfying (1). The endpoints in (1) give $C=2t+O(m)$ and $(b+2)C=2(N-p)+O(m+1)$. Consequently $C/N\to c_*$ uniformly over these triples, $t/N\to c_*/2$, and $(N-p)/N\to(b+2)c_*/2$. For large decks the calling transition lies strictly between the two betting tails. Give the opener those tails and the responder the top $C$ physical cards. The opener's inequalities on the two outer branches follow from (1) and strict monotonicity there. The partly calling rank lies in the strict negative central band, including its suit-dependent correction. For the responder the change is zero on every nonbetting rank between the tails. Within the low tail it is positive at its last betting rank even on an unbet suit, since it equals $(b+1)$ times that rank's positive bet count before the possible $+\rho$ correction. Within the high tail it is negative at its first betting rank even after $+\rho$, since it equals $-(b+1)$ times that rank's positive bet count before correction. Monotonicity of $E$ from Lemma 36 extends those signs to all lower and higher ranks. Both players therefore best respond. The same argument with a real minimizing $C_*$ and its symmetric defense proves separate first-player pure optimality for large decks whenever his positive and zero gain ranks admit balanced counts $bt=(b+2)p$.

Finally write $b=u/v$ in lowest terms, $h=\gcd(u,2)$ and $L=v(b+1)(b+4)/h$. The solutions to the balance are $p=us/h$, $t=(u+2v)s/h$ for integers $s>0$. As in source Corollary 35, shifting $n$ by $vL$, $s$ by $vm$, and $C$ by $2vm(u+2v)/h$ preserves the four inequalities exactly: both tail boundaries shift by whole ranks and both sides of each inequality acquire identical increments. Conversely for all sufficiently large decks $s>vm$ since $t$ grows linearly. Shifting back preserves the required positive counts and interior gap there. This proves eventual periodicity with modulus $vL$. An explicit finite test above covers each individual deck; the least common onset for the suited family has not been evaluated here.
