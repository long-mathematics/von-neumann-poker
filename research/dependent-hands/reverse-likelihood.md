# A sufficient condition for pure optimal play with dependent hands

**Research draft, 9 December 2026.** In continuous fixed-bet von Neumann poker, both players have pure optimal strategies if their hands have a continuous strictly positive density $h(x,y)$ on $[0,1]^2$ satisfying **reverse total positivity of order two** (RR2). The caller can use a single threshold. No exchangeability assumption is needed. This gives a sufficient condition for the general dependence question in Ferguson and Ferguson and in Kulhia and Kuikanmäki. [Ferguson and Ferguson, §5](https://www.math.ucla.edu/~tom/papers/poker1.pdf) · [Kulhia and Kuikanmäki, §23.3](https://zenodo.org/records/24840890)

RR2 means that for $x_1<x_2$ and $y_1<y_2$ one has $h(x_1,y_1)h(x_2,y_2)\le h(x_1,y_2)h(x_2,y_1)$. For any betting set $B$ of positive measure, the ratio $h(x,y_2)/h(x,y_1)$ is nonincreasing in $x$, including on $B$. Thus the posterior distribution of $X$ given a bet is stochastically smaller at $y_2$ than at $y_1$. This follows by normalizing the two restricted densities and integrating their difference, which crosses zero at most once from above. In particular $\Pr(X>y\mid B,Y=y)$ is nonincreasing in $y$.

Let $G(d)$ be the first player's best payoff against a call above $d$. Subtracting the fixed always-check payoff gives $G(d)$ up to a constant as the integral over $x$ of $\max(0,L(x,d))$, where $L$ is the gain from betting times the marginal density of $x$. This is continuous in $d$ and attains a minimum at some $d_*\in[0,1]$. At $x\ne d$ the threshold derivative of $L$ equals

```math
u(x,d)=\begin{cases}-b h(x,d),&x>d,\\(b+2)h(x,d),&x<d.\end{cases}
```

It comes from folding instead of calling in a strip of caller ranks. The difference quotients are uniformly bounded by $(b+2)\sup h$. At $d_*$ an optimal bettor includes every rank with $L>0$, excludes those with $L<0$, and is free to choose on $L=0$. Dominated convergence shows that the right derivative of $G$ is the integral of $u$ on $L>0$, plus the integral of $u_+$ on $L=0$. The left derivative has $\min(u,0)$ in its place. These are precisely the largest and smallest integrals $\int_Bu(x,d_*)\,dx$ over optimal betting sets. Every intermediate integral is attainable by a pure set: start at the minimizing choice on ties and sweep them in order of $x$, switching to the maximizing choice. The accumulated increase is a continuous integral of $|u|$.

At an interior minimum select an optimal $B$ with integral zero. This makes the caller indifferent at $d_*$, and the posterior monotonicity above makes calling above that point and folding below optimal at every rank. At $d_*=0$ select a set realizing the nonnegative right derivative: the caller already weakly prefers calling at zero, so can call everywhere. At $d_*=1$ use the nonpositive left derivative, giving optimal folding everywhere. A null betting set allows every call rule. Both strategies are therefore mutual best replies.

## A certified region of the two-parameter copula

For the polynomial density in the [research notes](dependent_hands_research_notes.md), put $u=1-2x$, $v=1-2y$. Expansion gives

```math
h h_{xy}-h_x h_y=4\theta+36\eta uv+\theta\eta(1+3u^2)(1+3v^2).
```

For a positive density, nonpositivity of this expression implies RR2 by integrating $(\log h)_{xy}$ over a rectangle. Thus $|\theta|+|\eta|<1$ and $4\theta+36|\eta|+16|\theta\eta|\le0$ certify a pure equilibrium for every bet. The region contains genuinely two-parameter cases, for example $(\theta,\eta)=(-1/2,1/32)$. The [benchmark equilibrium](polynomial-equilibrium.md) gives a distinct phase with necessary mixing at $(0,4/5)$ and bet two. The full phase diagram remains open.
