# A power-saving remainder for the unlimited integer-bet Newman value

For the distinct-card, ante-one Newman game, allow all positive integer opening bets through stabilization of the finite bet cap. With $u=3/(4\pi^2-36)$, $V_\infty=1-u$ and $C=(\sqrt2-1)\zeta(3/2)\sqrt u/\pi$, we obtain
```math
V_\infty-V(n,\infty)= C n^{-3/2}+O(n^{-7/4}).
```
We also give an explicit finite-deck error bound below. The order, sign and coefficient of a genuine second term remain open. We use the scalar formula of Kulhia and Kuikanmäki and the [leading-constant identity, equations (8) and (15)](newman_leading_constant.md). [Source, Theorems 45 and 47](https://zenodo.org/records/24840890)

## An explicit comparison at every deck

Write $g(y)=\mathrm{dist}(y,\mathbb Z)^2$ and $E(x)=g(x+1/2)+\sum_{s\ge1}g(2x/((s+1)(s+2)))$. Put $I=C/\sqrt u$. For any positive $x$ and integer $M\ge1$,
```math
\left|E(x)-I\sqrt x\right|\le
\frac34+\frac{M-1}{4}+\frac{2x}{(M+1)^2}. \tag{1}
```
In fact $I\sqrt x=\int_0^\infty g(2x/t^2)\,dt$. Compare summand $s$ with its integral on $[s+1,s+2]$. The missing initial interval and the isolated $g(x+1/2)$ cost at most $3/4$ in total. Each $s<M$ costs at most $1/4$. For $s\ge M$, use the global 1-Lipschitz bound on $g$ and the fact that both arguments lie between $2x/(s+2)^2$ and $2x/(s+1)^2$. The sum of the differences of those endpoints telescopes to the last term in (1).

At $x=u(n-1/2)$, add $\max((1-u)/4,|u-(1-u)/4|)$ to the right side of (1) and divide by $n(n-1)$. The result bounds the absolute difference between the actual value deficit and $I\sqrt{x}/(n(n-1))$ by the leading note's equation (8). For example, $M=\lceil(16x)^{1/3}\rceil$ gives a completely explicit error of order $n^{-5/3}$.

## An oscillatory sum estimate

Write $e(v)=\exp(2\pi i v)$. For $a\ge1$ put $f(t)=a/((t+1)(t+2))$. We prove the absolute estimate
```math
\sum_{s\ge1}(e(f(s))-1)-
\int_0^\infty(e(a/t^2)-1)\,dt
=O(a^{1/4}). \tag{2}
```
The tails converge absolutely. First compare the sum to the integral of $e(f(t))-1$ on $[1/2,\infty)$, assigning to each integer $s\ge1$ its length-one interval centered at $s$. The change of variable $v=\sqrt{(t+1)(t+2)}$ transforms the latter integral to the one in (2) with a bounded absolute error. Its lower limit shifts by a constant, and the new Jacobian $v/\sqrt{v^2+1/4}$ differs from 1 by an integrable function there.

The following exponential sum bound will be used for consecutive integers in $[N,2N]$. If $f''\asymp\lambda>0$ throughout the range extended by two units, then
```math
\left|\sum e(f(s))\right|\ll N\sqrt\lambda+\lambda^{-1/2}.
```
Here all comparison constants are absolute when the derivative bounds are. To see this, the increments $d_s=f(s+1)-f(s)$ are increasing, with successive differences comparable to $\lambda$. For $\lambda\ge1/16$ the trivial bound suffices. Otherwise set $\epsilon=\sqrt\lambda$. In a unit interval of increments there are $O(1+\epsilon/\lambda)$ indices within $\epsilon$ of either integer endpoint. On the remaining consecutive indices, sum $e(f(s))=(e(f(s))-e(f(s+1)))/(1-e(d_s))$ by parts. The reciprocal has real part $1/2$ and monotone imaginary part bounded by $O(1/\epsilon)$, so its supremum and total variation are $O(1/\epsilon)$. There are $O(1+N\lambda)$ unit intervals, giving the estimate.

For (2) ignore bounded $a$ by increasing the absolute constant. Split the rank axis at integers near $a^{1/4}$ and $Y=a^{3/8}$. The first range costs $O(a^{1/4})$ just by its length. Break the middle range into dyadic intervals, truncating the last as needed. On a block of scale $N$ we have $|f'|\asymp a/N^3$ and $f''\asymp a/N^4$. These follow by differentiating $f(t)=a\int_1^2(t+v)^{-2}\,dv$. The constant terms $-1$ cancel between the sum and its matched integration interval. The exponential sum costs $O(\sqrt a/N+N^2/\sqrt a)$ by the bound just proved. The corresponding integral costs $O(N^3/a)$ by integration by parts using monotonicity of $f'$. The geometric sums are $O(a^{1/4})$ since $a^{1/4}\ll N\ll a^{3/8}$.

In the final range compare each summand with its integral using the midpoint rule. The linear Taylor term integrates to zero, and the total error is bounded by a constant times the integral of $|(e(f))''|$ on the range, by the integral Taylor remainder on each cell. This is
```math
O\left(\int_{Y-O(1)}^\infty (a t^{-4}+a^2t^{-6})\,dt\right)
=O(a/Y^3+a^2/Y^5)=O(a^{1/8}).
```
Together the three ranges give (2).

## Application to the value

Use the absolutely convergent Fourier expansion
```math
g(y)=\frac1{\pi^2}\sum_{j\ge1}\frac{(-1)^{j+1}}{j^2}
(1-\cos(2\pi jy)).
```
Both sum and integral may be interchanged with this series separately. Indeed the sum over $s$ of $|1-e(j2x/((s+1)(s+2)))|$ is $O(\sqrt{jx})$ for $x\ge1$, splitting at $s=\sqrt{jx}$ and using $|1-e(t)|\le\min(2,2\pi|t|)$. The integral has the same bound. Apply the real part of (2) with $a=2jx$. Summing its error against $j^{-2}$ costs $O(x^{1/4}\sum_j j^{-7/4})$. Hence
```math
E(x)=I\sqrt{x}+O(x^{1/4}).
```
At $x=u(n-1/2)$ optimization adds only a bounded total by the leading note's equation (8). Dividing by $n(n-1)$ and expanding the elementary leading factor gives the asserted $O(n^{-7/4})$ value remainder.
