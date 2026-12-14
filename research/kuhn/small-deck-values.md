# The mixed-value cutoff at bets between one and two

**Research draft, 9 December 2026.** Kulhia and Kuikanmäki's §12 asks for the least deck size from which their Theorem 2 gives the true mixed value. This cutoff concerns the value itself. Conjectures 28 and 29 concern the separate costs of pure play. [Source, Theorem 2 and §12](https://zenodo.org/records/24950569) · [Pure-loss cutoffs](sharp-onsets.md)

For every **real** bet $1<b<2$ the least deck size for the mixed-value formula is **4**. At $b=1$ and $b=2$ it is **3**. On a three-card deck the formula agrees with the value exactly at those two positive bets.

The [13 December drafts](../../papers/kuhn-all-bets/README.md) extend this calculation to all positive real bets and determine the sharp onset for the full optimal sets. The interval argument below remains a separate check.

## Three cards at all bets

The actual value multiplied by six is
```math
6V(3)=
\begin{cases}
-b^2/(2+b),&0<b\le1,\\
-b(2-b)/(2+b),&1\le b\le2,\\
0,&b\ge2 .
\end{cases}
```

For $0<b\le2$ put $g=b/(2+b)$ and $t=(2-b)/(2+b)$. Against an opening, Player 2 calls with probabilities $(0,t,1)$ and after a check bets with probabilities $(g,0,1)$, in increasing rank order. At the bottom card opening and check-folding tie. At the middle card both checks beat opening. At the top, the difference between opening and check-calling is $b(t-g)$. Player 1 can attain the resulting upper bound as follows.

| Range | Lowest card | Middle card | Highest card |
|---|---|---|---|
| $0<b\le1$ | Open with probability $g$, otherwise check-fold | Check-call with probability $2/(2+b)$, otherwise check-fold | Open |
| $1\le b\le2$ | Check-fold | Check-call with probability $t$, otherwise check-fold | Check-call |

In the first row the changes from calling an opening at the three opponent ranks are $b,0,-(2+b)g$. The changes from betting after a check are $0,0,-2b/(2+b)$. In the second row there are no openings and the latter changes are $0,b,-bt$. Thus Player 2's choices at every rank minimize the return of these plans, including her fractional choices. At $b=1$ both rows are optimal. Subtracting this value from the source's three-card expression gives $b^2(1-b)/((1+b)(2+b))$ for $0<b<1$, $b(2-b)(b-1)/((1+b)(2+b))$ for $1\le b\le2$, and $2b(b-2)/((1+b)(2+b))$ for $b>2$. These differences give the stated equality set.

On **any** deck $n\ge3$, there is a pure equilibrium worth zero if $b\ge2(n-2)$. Always check, and when facing a bet call only with the top rank, for both players. Against a first-player opening at $c<n$ the gain over showdown is $2(n-c)-(2+b)\le0$; at the top it is zero. Against a first-player check the change when Player 2 bets at $d<n$ is $b-2(n-d-1)\ge0$ in Player 1's payoff; at the top it is zero. Thus neither player can improve. Conversely this particular all-check profile fails at the bottom rank when $b<2(n-2)$.

## The continuum of bets from one to two

The sufficient real bound in Theorem 2 is at most 7 throughout this interval, by convexity of its two constituent functions and their endpoint values. Only decks 4, 5 and 6 require verification after the three-card calculation. The [symbolic checker](check_value_interval.py) constructs the two source strategies independently from their block masses and compares their two best-reply bounds exactly. For $n=4,5$ it uses the full open interval $(1,2)$; for $n=6$ it splits at $4/3$ and $3/2$.

Specifically, put $d_1=1+\lfloor\mu\rfloor$, $d_2=n-\lfloor\nu\rfloor$ as in the source. The block endpoints of Player 1's successive opening, folding, calling and opening actions are $p,s,e,n$, where
```math
s=(2bd_2-b+2d_1)/(2+2b),\qquad e=2d_2-1-s,\qquad p=b(n-e)/(2+b).
```
Player 2 calls on the top $\lambda$ cards and bets on the bottom $\mu$ and top $\nu$ cards, splitting fractional ranks. Against either strategy, the payoff of every pure action at a rank is a rational function on each branch. A midpoint selects a proposed branch. To certify each resulting inequality throughout $(l,h)$ the checker substitutes $b=(l+hu)/(1+u)$ for $u>0$ and verifies the coefficient signs of the resulting polynomials. It proves the action probabilities are valid and the upper and lower best-reply bounds equal the source's formula identically. The value of the finite game is continuous in its payoff entries, and $\{x\}(1-\{x\})$ is continuous at integers. This includes every subdivision endpoint and finishes the sharp-cutoff proof. The cutoff as a function of all positive real bets outside this interval and the corresponding sharp equilibrium-face bounds remain open.
