# The equilibrium for two shares of a uniform random division

**Research draft, 9 December 2026.** Divide one unit uniformly on the simplex into $N$ shares. Two players receive distinct coordinates and play fixed-bet von Neumann poker with ante one and bet $b>0$. Kulhia and Kuikanmäki give the zero-value threshold for every $N$ and solve the positive-value game for $N=3$. Their §23.3 asks for the solution for $N\ge4$. The following pure equilibrium and value cover that entire range. [Source, Proposition 38 and Theorem 39](https://zenodo.org/records/24840890)

**Theorem.** Let $m=N-2\ge1$ and $0<b<2^{m+1}-2$. Define

```math
r=\left(\frac2{b+2}\right)^{1/m},\qquad s=2^{1/m},\qquad
K=\left[\left(\frac r{2r-1}\right)^m+
\frac b{b+2}\left(\frac s{2s-1}\right)^m\right]^{1/m}.
```

An equilibrium is to bet on $[0,a)\cup(\kappa,1]$ and call on $(d,1]$, where

```math
d=\frac{K-1}{2K-1},\qquad
a=\frac{d-1+r}{2r-1},\qquad
\kappa=\frac{s+d-1}{2s-1}.
```

The first player's net value per hand is

```math
V=1-\left(1+\frac b2\right)(1-d)^m .
```

For $b\ge2^{m+1}-2$, Proposition 38 gives value zero and a pure equilibrium with both cutoffs at $1/2$. The same proposition covers $N=2$ for every positive bet.

## Best response to the calling threshold

The conditional upper tail of $Y$ given $X=x$ is $[(1-x-y)_+/(1-x)]^m$. Multiply the gain from betting over checking by $(1-x)^m$. Against calls above $d<1/2$, summing the terminal payoffs gives the two branches

```math
\begin{array}{ll}
2(1-2x)^m-(b+2)(1-x-d)^m, & x<d,\\
b[(1-x-d)_+^m-2(1-2x)_+^m], & x\ge d .
\end{array}
```

Here $1/2<r<1$ and $s>1$. Also $K>r/(2r-1)>1$. The function $t\mapsto(t-1)/(2t-1)$ increases on $t>1$, so $1-r<d<1/2$. On $x<d$, taking $m$th roots shows that betting improves the payoff precisely for $x<a$. On $d\le x<1/2$ the second branch is positive precisely for $x>\kappa$. On $x\ge1/2$ the second branch is nonnegative and vanishes for $x\ge1-d$. The definitions give $0<a<d<\kappa<1/2$. Betting on the displayed set is a best response, including the hands where either action is optimal.

## Best response to the betting set

Conditional on observing a bet, the caller's decision depends on the posterior probability that the bettor's hand beats her own. This probability is nonincreasing in her rank. Indeed for $y_2>y_1$, the ratio of the unnormalized densities of $X$ at the two ranks is

```math
\left(\frac{1-y_2-x}{1-y_1-x}\right)^{m-1}
\quad(0<x<1-y_2),
```

and zero on the remainder of the first support. The ratio is nonincreasing in $x$ (constant on the common support for $m=1$). Restricting both densities to the same betting set preserves this order. After normalization the second law is stochastically smaller, by comparing the two densities on either side of their crossing. Its upper-tail probability at the larger cutoff $y_2$ therefore also decreases. The betting set contains a neighborhood of zero, so every $0<y<1$ gives positive posterior normalizing mass.

At $y=d$, equality of the call and fold payoffs requires

```math
b(1-d-\kappa)^m=(b+2)\big[(1-d)^m-(1-d-a)^m\big].
```

The factors at the endpoints are $1-d-a=(1-2d)r/(2r-1)$ and $1-d-\kappa=(1-2d)s/(2s-1)$. Substitution gives $(1-d)/(1-2d)=K$, exactly the choice in the statement. At smaller $y$ the bettor is at least as likely to win as at $d$, so folding is optimal. At larger $y$ calling is optimal. This establishes the saddle point.

## Value

Always checking has value zero by exchangeability. The density of $X$ is $(m+1)(1-x)^m$, cancelling the denominator of the two gain branches. Their integrals over the two betting intervals give

```math
\begin{aligned}
V={}&1-(1-2a)^{m+1}-(b+2)\big[(1-d)^{m+1}-(1-d-a)^{m+1}\big]\\
 &+b\big[(1-d-\kappa)^{m+1}-(1-2\kappa)^{m+1}\big].
\end{aligned}
```

At the endpoints, $1-d-a=r(1-2a)$ and $1-d-\kappa=s(1-2\kappa)$. Also $1-2a=(1-2d)/(2r-1)$ and $1-2\kappa=(1-2d)/(2s-1)$. Using $r^m=2/(b+2)$, $s^m=2$, and $K(1-2d)=1-d$ reduces the integral to the stated value. For $N=3$, substitution gives $V=b(2-b)^2/(12+20b-b^2)$ as in Theorem 39. The proof allows indifference at individual thresholds and on the high hands that nobody calls.
