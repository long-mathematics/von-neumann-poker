# What randomization is worth at irrational bets in finite Kuhn poker

9 December 2026

Each player antes one chip and receives one of $n$ distinct ranks, dealt without replacement. Player 1 may open for a fixed bet $b>0$ or check. After a check, Player 2 can bet the same amount or check to showdown. A player facing a bet can call or fold. Let $V(n)$ be the value per deal and $V_1(n)$ the largest payoff Player 1 can guarantee using a pure strategy. Write $W_1(n)=n(n-1)(V(n)-V_1(n))$.

**Theorem.** For each irrational $b>0$ and each finite $A\ge0$, the set of deck sizes with $W_1(n)\le A$ has natural density zero. In particular,

```math
\limsup_{n\to\infty} W_1(n)=\infty.
```

There also exists an infinite sequence of deck sizes with $W_1(n)=O_b(1)$. Thus the loss grows beyond any fixed bound on a set of density one, while returning to a bounded range infinitely often. For rational bets, Kulhia and Kuikanmäki's Theorem 27(a) gives bounded loss. Together these statements classify boundedness for every positive bet.

The question and the finite equilibrium come from Jaakko Kulhia and Jari Kuikanmäki, *Kuhn Poker with n Cards and Any Bet Size*, §§3–4, 6, 8, 10 and 12. The argument below uses their Theorem 2 and the payoff identities of Lemmas 1, 14 and 19. All loss estimates below are in chips summed over the ordered deals. [Source preprint, 7 December 2026](https://zenodo.org/records/24950569)

## 1. The cost of a bluff/value-bet mismatch

Fix $b$ throughout. Set $m=n-1$, $\alpha=b/(2+b)$, and define

```math
\mu=\frac{bm}{(1+b)(2+b)},\quad \nu=\frac{m}{1+b},\quad
\lambda=\mu+\nu,\qquad
d_1=1+\lfloor\mu\rfloor,\quad d_0=n-\lfloor\lambda\rfloor,\quad d_2=n-\lfloor\nu\rfloor.
```

For all sufficiently large $n$, the source's optimal strategy $y$ for Player 2 calls an opening bet above $d_0$ and folds below it. After a check it bets below $d_1$ and above $d_2$, and checks strictly between them. At the three boundary cards it uses the corresponding fractional parts of $\lambda,\mu,\nu$. The limiting positions of $d_1,d_0,d_2$, divided by $n$, are respectively

```math
h=\frac{b}{(1+b)(2+b)},\qquad g=\frac{b}{2+b},\qquad k=\frac{b}{1+b},\qquad 0<h<g<k<1.
```

For an arbitrary pure plan $x$, label each rank $B$ (open), $K$ (check and call), or $F$ (check and fold). Let $D(x)$ be the mixed value minus the guarantee of $x$, both summed over deals. Thus $W_1(n)=\min_x D(x)$. Decompose $D(x)=S+R_z+R_w$. Here $S$ is the sum, over Player 1's cards, of the payoff lost by the chosen action against $y$ relative to the best action at that card. The other terms are Player 2's gains from changing her response to an opening bet and her action after a check, respectively. These are sums of nonnegative terms, card by card. This is the exact decomposition in the proof of source Lemma 19, valid for general $b$ as noted in the proof of Theorem 27.

Superscripts $+$ and $-$ count the cards of the indicated type strictly above and below Player 2's rank $d$. Calling an opening bet, or betting after a check, changes Player 1's summed payoff at $d$ by, respectively,

```math
z(d)=bB^+(d)-(2+b)B^-(d),\qquad
w(d)=b\big(K^+(d)-K^-(d)\big)-2F^+(d).
```

If $y$ calls with probability $\gamma$, its contribution to $R_z$ is $\gamma z_+ +(1-\gamma)z_-$, where $u_\pm=\max(\pm u,0)$. The contribution to $R_w$ has the same form with the probability of betting after a check and $w$ in place of $\gamma$ and $z$.

Let $L$ and $H$ count opening bets strictly below and strictly above $d_0$. There is a constant $c_b>0$ such that, for every pure plan and all sufficiently large $n$,

```math
D(x)\ \ge\ c_b n\min\{1,\ |bH-(2+b)L|\}. \tag{1}
```

To see this, take an integer radius $r=\lfloor n\min(g-h,k-g)/4\rfloor$ about $d_0$. The entire band lies strictly between $d_1$ and $d_2$. In this middle region, the best check action's payoff advantage over opening is the following quantity, from the proof of source Lemma 14.

```math
\begin{cases}
2(c-1-\mu), & d_1<c<d_0,\\
b\lfloor\lambda\rfloor-2\mu, & c=d_0,\\
b(1+2(n-c)-2\nu), & d_0<c<d_2.
\end{cases} \tag{2}
```

Each expression is at least a positive constant times $n$ on its part of the band. At $d_0$ its ratio to $n$ tends to $2(g-h)>0$. Hence a single opening bet there or elsewhere in the band costs at least $c_b n$ in $S$. If the entire band checks, $z(d)=bH-(2+b)L$ throughout it. The $r$ strict ranks on the left fold under $y$ and the $r$ on the right call. Whichever sign $z$ takes, one of those sides contributes $r|z|$ to $R_z$. Reducing $c_b$ if necessary gives (1). This argument allows every assignment of $K$ and $F$.

## 2. How post-check play restricts the number of high bets

Put $s=2/((1+b)(2+b))$. We prove that, uniformly over all pure plans with $E=D(x)\le c_b n/2$,

```math
|H-sm|=O_b(1+\sqrt E). \tag{3}
```

Constants in $O_b$ may depend only on the fixed bet. Write $t=2+\lceil\sqrt E\rceil$. The number of cards of the following three types is $O_b(t)$ in total.

- $K$ strictly below $d_1$,
- $B$ strictly between $d_1$ and $d_2$,
- $F$ strictly above $d_2$.

Indeed, the first type loses $(2+2b)(\mu-c)+(2+b)$ against $y$, and the third loses $(2+2b)(\nu-(n-c))-(2+b)$. These differences follow from source Lemma 14. For the middle type use (2). Away from the $t$-neighborhoods of $d_1,d_2$, each such action loses at least a constant times $t$ for all sufficiently large $n$. At $d_0$ the cost is of order $n$. There are $O(t)$ cards in the neighborhoods and at most $O_b(E/t)$ costly actions outside, since $S\le E$. The boundary cards themselves contribute at most two further exceptions.

We also have $|w(d_i)|=O_b(t)$ for $i=1,2$. The difference between consecutive values is

```math
w(d+1)-w(d)=2F(d+1)-b\big(K(d)+K(d+1)\big),
```

where $F(d),K(d)$ are indicators, so its absolute value is at most $2+2b$. On the $t$ strict ranks on the betting side of either boundary, $\sum w_+\le E$. On the $t$ strict ranks on the checking side, $\sum w_-\le E$. These intervals fit for all sufficiently large $n$, as their available lengths are proportional to $n$ and $t=O_b(\sqrt n)$. Some card on the first side has $w\le E/t$ and some card on the second has $w\ge-E/t$. Moving back at most $t$ ranks bounds $|w(d_i)|$ by $E/t+(2+2b)t$. This also covers boundary cards at which $y$ uses a pure action.

Let $J=d_2-d_1-1$, $T=n-d_2$, and let $U,Q$ count $K$ in the strict middle and strict high regions, respectively. Substituting the three exception counts into the exact definition of $w$ yields

```math
\begin{aligned}
w(d_1)&=(b+2)U+bQ-2J+O_b(t),\\
w(d_2)&=b(Q-U)+O_b(t),\\
H&=T-Q+O_b(t).
\end{aligned}
```

For the first equation the middle contributes $U$ calls and $J-U+O_b(t)$ folds. The low calls and high folds enter the error. For the second, the calls below $d_2$ total $U+O_b(t)$ and the high folds again enter the error. In the third, only middle bets, high folds, and the boundary card $d_2$ can change the count. Thus $Q=U+O_b(t)=J/(1+b)+O_b(t)$. Since $T=\nu+O(1)$ and $J=gm+O(1)$, we get $H=T-J/(1+b)+O_b(t)=sm+O_b(t)$, proving (3).

## 3. Sparse integers force density zero

Fix $A\ge0$. For every sufficiently large deck with $W_1(n)\le A$, choose a minimizing pure plan. Equations (1) and (3) give integers $H,L$ such that, for constants $C_{b,A},K_{b,A}$ independent of $n$,

```math
|H-s(n-1)|\le K_{b,A},\qquad |\alpha H-L|\le C_{b,A}/n. \tag{4}
```

In particular $H\to\infty$ along any infinite sequence of such decks. The map $b\mapsto b/(2+b)$ takes irrational bets to irrational numbers, since its inverse is $2\alpha/(1-\alpha)$. For any integer $P\ge1$, the minimum distance to the nearest integer among $\alpha,2\alpha,\ldots,P\alpha$ is positive. Two distinct counts $H,H'$ from sufficiently large qualifying decks therefore differ by more than $P$. Otherwise subtracting the two approximations in (4) would give a smaller distance.

For a fixed $H$, the first inequality of (4) permits at most $1+\lfloor 2K_{b,A}/s\rfloor$ deck sizes. Up to deck size $N$, the possible counts lie below $sN+O_{b,A}(1)$. After the finite initial segment the spacing estimate leaves at most $1+(sN+O_{b,A}(1))/P$ distinct counts. Dividing by $N$ and then taking $P\to\infty$ gives density zero. This proves unboundedness and the first part of the theorem.

## 4. A bounded subsequence

Let $p/q$ run over continued-fraction convergents to $\alpha$, so $|\alpha q-p|\le 1/q$. Take $m$ to be a nearest integer to $q/s$ and $n=m+1$. Choose $H=q$, $L=p$, and put $Q=T-H$. Then $H=sm+O_b(1)$ and $Q=J/(1+b)+O_b(1)$. Assign actions by rank as follows.

| Cards | Action in increasing rank order |
|---|---|
| $1,\ldots,d_1$ | Open the lowest $L$, then check-fold |
| $d_1+1,\ldots,d_2-1$ | Check-fold the lowest $J-Q$, then check-call |
| $d_2$ | Check-call |
| $d_2+1,\ldots,n$ | Check-call the lowest $Q$, then open the highest $H$ |

These blocks fit for all sufficiently large convergents. Both $Q$ and $J-Q$ grow linearly, $H>0$, and $d_1-L=(h-\alpha s)m+O_b(1)$ with $h-\alpha s=b^2/((1+b)(2+b)^2)>0$. Every chosen action is best against $y$ at its rank by source Lemma 14, so $S=0$. The function $z$ is nonincreasing and equals $\delta=bH-(2+b)L$ between the opening blocks, including $d_0$. Therefore each of its wrong-sign contributions is at most $|\delta|$, including the fractional call at $d_0$. This gives $R_z\le n(2+b)/q=O_b(1)$.

At the post-check boundaries, $w(d_2)=0$ and $u=w(d_1)=(2+2b)Q+b-2J=O_b(1)$. At distance $i$ below $d_1$, the values are $u-2i$ for $1\le i\le d_1-L$, including rank $L$. On the first $J-Q$ middle ranks they are $u+2i$. On the remaining $Q$ middle ranks, counted backwards from $d_2$, they are $2bi$. Above $d_2$ they are $-2bi$ for the first $Q$ ranks, and negative on the remaining opening ranks for all sufficiently large $q$. Below $L$ they are constant and negative. These formulas follow from the first-difference identity in §2. Only $O_b(1)$ cards near $d_1$ can have the wrong sign, each by $O_b(1)$. The fractional action at $d_1$ costs at most $|u|$. Hence $R_w=O_b(1)$ and $W_1(n)\le D(x)=O_b(1)$, as asserted.

The argument identifies the deck sizes for this subsequence from the bet alone. The [companion growth proof](exact-growth.md) determines the upper exponent. The limiting distributions in Kuhn poker remain open. The related [von Neumann manuscript](../../papers/diophantine-distributions/poker_diophantine_distribution.tex) gives such results in the game where an opening check leads directly to showdown.
