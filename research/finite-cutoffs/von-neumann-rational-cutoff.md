# The sharp cutoff for the rational-bet first-player formula in von Neumann poker

**Research draft, 9 December 2026.** Kulhia and Kuikanmäki's Theorem 14(b) gives an explicit sufficient deck size for the eventual summed pure guarantee at a positive rational bet. Their §23.1 asks for the least such size. The finite maximum below gives it directly from the numerator and denominator. Its indices are imbalance classes and translates of a betting strategy. It requires neither scanning deck sizes up to a sufficient bound nor solving a game for each candidate deck. [Source, Theorems 14–15, Lemma 27 and §23.1](https://zenodo.org/records/24840890) · [Exact implementation](von_neumann_cutoff.py)

Write $b=u/v>0$ in lowest terms, $h=\gcd(u,2)$, $A=u/h$, $B=(u+2v)/h$, $D=(b+1)(b+4)$ and $L=A+(b+2)B=vD/h$. The balanced betting counts are integer multiples of $(A,B)$, and $L$ need not be integral. At deck size $n\ge2$ put $c=n-1/2$. The formula whose least onset is sought is
```math
n(n-1)V_1(n)=\Lambda_n,\qquad
\Lambda_n=\frac bD\left(c^2-\mathrm{dist}(c,L\mathbb Z)^2\right).
```

## The finite maximum

For each nonzero integer $i$ in $[-B,A]$, use the unique $1\le p\le A$ with $Bp\equiv-i\pmod A$ and set $t=(i+Bp)/A$, $\sigma=hi/v$. Form the adjusted center $y=(D/b)(p-\max(-\sigma,0)/2)$ and the following coefficients.
```math
(\kappa,\tau)=
\begin{cases}
((b+2)\sigma/b,\,0),&\sigma>0,\\
((b+2)s,\,Ds(2+(b-1)s)/(4b)),&\sigma=-s<0.
\end{cases}
```
Let $d=y-L\lfloor y/L\rfloor$, $f=L-d$ and $\rho=\kappa y+\tau$. Omit the class if $d=0$. Take all integer $j$ between the following inclusive endpoints:
```math
j_{\min}=\max\!\left(0,\left\lceil\frac{1-t}{B}\right\rceil,
                          \left\lceil\frac{1+p-t}{B-A}\right\rceil\right),
\qquad
j_{\max}=\left\lceil\frac{df-\rho}{\kappa L}\right\rceil-1.
```
Write $y_j=y+jL$, $\rho_j=\rho+j\kappa L$. The candidate last exceptional deck on this translate is
```math
N_{ij}=\left\lceil\frac12+y_j+\frac f2-\frac{\rho_j}{2f}\right\rceil-1.
```
Retain it just if
```math
N_{ij}\ge p+t+j(A+B),\qquad
N_{ij}>\frac12+y_j-\frac d2+\frac{\rho_j}{2d}.
```
Then the answer is
```math
\boxed{\displaystyle n_*(u/v)=1+\max\big(\{1\}\cup\{N_{ij}:\text{retained}\}\big).}
```
This is a finite floor/ceiling and maximum expression with explicit bounds in $u,v$. The ceiling minus one keeps an integral upper endpoint out of an open winning interval.

## Crossing the balanced guarantee

Theorem 14(b) gives $n(n-1)V_1(n)\ge\Lambda_n$ on every legal deck. Theorem 15 says a strict improvement must come from integer low and high betting counts $p',t'\ge1$, $p'+t'\le n$, with $-(b+2)\le\sigma=bt'-(b+2)p'\le b$. The guarantee, summed over ordered deals, is
```math
E=p'(2c-m)-\max(-\sigma,0)(n-p'-t'),\qquad m=p'+(b+2)t'.
```
Calling all bets bounds the guarantee above by $b(t'-p')(n-p'-t')$ (source proof of Theorem 15). Since $\Lambda_n\ge0$, we need only $t'>p'$. A balanced strategy cannot give a strict improvement. Because $A,B$ are coprime, all other strip candidates are exactly $(p',t')=(p+jA,t+jB)$ from the finite maximum, before imposing its upper bound on $j$. The lower bound on $j$ ensures $p',t'\ge1$ and $t'>p'$.

The guarantee is an affine function of $c$. With $y_j=(D/b)(p'-\max(-\sigma,0)/2)$, direct expansion gives
```math
\frac Db E=2cy_j-y_j^2-\rho_j,\qquad \rho_j=\kappa y_j+\tau .
```
For $\sigma>0$, use $m=y_j+(b+2)\sigma/b$. For $\sigma=-s<0$, use $m=y_j+(b+3)s/2$, $p'+t'=(2m+s)/(b+4)$ and $n=c+1/2$. These substitutions give the two coefficients displayed above. On the negative branch $p'-s/2=b(t'-p')/2>0$, hence $y_j>0$ on both branches. Also $2+(b-1)s>0$ for $0<s\le b+2$: when $b<1$ its lower bound is $2-(1-b)(b+2)=b+b^2$. Thus $\rho_j>0$.

The function $D\Lambda_n/b$ is the maximum of $2cx-x^2$ for $x\in L\mathbb Z$. An adjusted center $y_j$ on that lattice cannot improve it, by positivity of the penalty. Otherwise compare the line of the betting strategy with the balanced lines at the bracketing centers $x=y_j-d$ and $x'=y_j+f$. To beat both requires
```math
y_j-d/2+\rho_j/(2d)<c<y_j+f/2-\rho_j/(2f).
```
This condition suffices as well. Since its interval lies inside $(x,x')$, a nearest balanced center must be one of these two. Its length is positive just when $\rho_j<df$, giving precisely $j_{\max}$. On each such translate, $N_{ij}$ is the largest integer deck below the upper endpoint after putting $n=c+1/2$. If it misses the lower endpoint or fails $p'+t'\le n$, every smaller deck on that translate also fails. Otherwise it is an actual exceptional deck. This proves the stated sharp cutoff.

## Examples and checks

| Bet | $1/2$ | $2/3$ | $1/3$ | $3/2$ | $2/5$ | $3/5$ | $5/3$ | $7/4$ | $5/2$ | $7/5$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Least deck | 10 | 8 | 29 | 126 | 25 | 535 | 388 | 856 | 343 | 1719 |

The first four match the finite results in source §22. The checker compares five rational cases with direct optimization throughout the complete small-deck range given by Theorem 14(b). It also recovers Theorem 14(a)'s cutoffs for each of the twelve integer bets $1,\ldots,12$. For a single bet run, for example, `python3 research/finite-cutoffs/von_neumann_cutoff.py 7/5`. The formula concerns separate pure optimal play by the first player and the onset of the balanced guarantee.
