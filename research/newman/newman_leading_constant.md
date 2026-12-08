# The exact leading constant for finite Newman poker with unrestricted integer bets

This note sharpens the repository's proved estimate
$V_\infty-V(n,\infty)=\Theta(n^{-3/2})$
to an asymptotic equivalent. It is a deduction from the scalar value formula in Jaakko Kulhia and Jari Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker* (2026), [Zenodo record 24840890](https://zenodo.org/records/24840890), Theorem 45, and [the lattice reformulation](newman_extension_notes.md#2-exact-lattice-representation), §§2–3. The model and the interpretation of the unrestricted value follow that note and the source's Theorem 47(b).

**Scope.** There are $n\ge 2$ distinct ordered cards, two are dealt without replacement, and each player antes one. Player 1 checks or chooses a positive **integer** opening bet; Player 2 folds or calls. There are no raises. Write $V(n,b)$ for the value with available bets $1,\ldots,b$, and $V(n,\infty)$ for the eventual, stabilized value as the finite cap $b$ increases. In particular, this theorem concerns integer bets and this finite-cap interpretation of the unrestricted game.

**Status and dependence.** The proof is analytic. The source provides the scalar reduction; the explicit leading constant is the refinement established here. The [earlier order proof](newman_extension_notes.md#8-exact-order-of-approach-to-the-unlimited-bet-limit) remains valid and is preserved.

## Theorem

Put

```math
u=\frac{3}{4\pi^2-36},\qquad
V_\infty=1-u=\frac{4\pi^2-39}{4\pi^2-36}.
```

Then, as $n$ tends to infinity through integers,

```math
\boxed{
n^{3/2}\bigl(V_\infty-V(n,\infty)\bigr)
\longrightarrow
C=\frac{(\sqrt2-1)\zeta(3/2)\sqrt u}{\pi}
=0.3198746222940454094\ldots .
}
```

Equivalently,

```math
V(n,\infty)=V_\infty-Cn^{-3/2}+o(n^{-3/2}).
```

## 1. The exact infinite lattice objective

For $s\ge 1$, let

```math
T_s=\frac{(s+1)(s+2)}2,\qquad
g(y)=\operatorname{dist}(y,\mathbb Z)^2,\qquad
\phi(y)=y^2-g(y).
```

The existing scalar lattice formula says, for $c=n-1/2$,

```math
n(n-1)V(n,b)
=\min_{x\in\mathbb R}
\left\lbrace \phi(c-x)+\sum_{s=1}^b\phi(x/T_s)\right\rbrace .
\tag{1}
```

Its minimum may be restricted to $0\le x\le n-1$. Since $\phi(y)=0$ for $|y|\le 1/2$, all terms with $T_s\ge 2(n-1)$ vanish throughout this interval. Consequently the infinite sum is locally finite, and increasing the cap beyond these indices leaves the objective on the minimizing interval unchanged. Thus

```math
F_\infty(n):=n(n-1)V(n,\infty)
=\min_{x\in\mathbb R}
\left\lbrace \phi(c-x)+\sum_{s=1}^\infty\phi(x/T_s)\right\rbrace .
\tag{2}
```

The same interval restriction remains valid for the infinite objective: for $x<0$, its first term is at least $\phi(c)$; for $x>n-1$, its bet terms are at least their values at $n-1$, where the first term is zero. This also makes the passage from finite caps precise.

Define

```math
E_\infty(x)=g(x+1/2)+\sum_{s=1}^\infty g(x/T_s).
\tag{3}
```

This series converges locally uniformly, because $g(y)\le y^2$ and $\sum_sT_s^{-2}<\infty$. A telescoping calculation gives

```math
\sum_{s=1}^\infty\frac1{T_s}=1,
\qquad
K_\infty:=\sum_{s=1}^\infty\frac1{T_s^2}
=\frac{4\pi^2}{3}-13,
\qquad
1+K_\infty=\frac1u.
\tag{4}
```

For the second identity, put $j=s+1$ and use

```math
\frac1{j^2(j+1)^2}
=\frac1{j^2}+\frac1{(j+1)^2}-\frac2{j(j+1)}.
```

Since n is an integer, $g(c-x)=g(x+1/2)$. Completing the square in (2) therefore yields the exact identity

```math
F_\infty(n)
=(1-u)c^2+
\min_{x\in\mathbb R}
\left\lbrace \frac{(x-uc)^2}{u}-E_\infty(x)\right\rbrace .
\tag{5}
```

## 2. Optimization changes the energy by only a bounded amount

The periodic function $g$ is globally 1-Lipschitz: between successive half-integers its derivative has absolute value at most one, and $g$ is continuous at the boundaries. By (4),

```math
|E_\infty(x)-E_\infty(y)|
\le\left(1+\sum_{s=1}^\infty T_s^{-1}\right)|x-y|
=2|x-y|.
\tag{6}
```

For any real $x_0$, evaluation at $x=x_0$ gives one bound, and (6) gives the other:

```math
-E_\infty(x_0)-u
\le
\min_x\left\lbrace \frac{(x-x_0)^2}{u}-E_\infty(x)\right\rbrace
\le -E_\infty(x_0).
\tag{7}
```

Indeed the lower bound follows from

```math
\frac{h^2}{u}-2|h|\ge-u.
```

This also shows directly that the objective being minimized is coercive. Applying (7) at $x_0=uc$, and using $c^2=n(n-1)+1/4$, gives the useful exact bounded-remainder form

```math
\boxed{
n(n-1)\bigl(V_\infty-V(n,\infty)\bigr)
=E_\infty\bigl(u(n-1/2)\bigr)-\frac{1-u}{4}+\eta_n,
\quad 0\le\eta_n\le u.
}
\tag{8}
```

It remains to find the leading growth of $E_\infty(x)$.

## 3. The energy has a scaling limit

We claim that

```math
\frac{E_\infty(x)}{\sqrt x}
\longrightarrow
I:=\int_0^\infty g(2/t^2)\,dt
\qquad (x\longrightarrow+\infty).
\tag{9}
```

The first term in (3) is bounded by $1/4$ and does not affect the limit. Put $h=x^{-1/2}$ and $t_s=sh$. Then

```math
\frac1{\sqrt x}\sum_{s=1}^\infty g(x/T_s)
=h\sum_{s=1}^\infty
g\!\left(\frac{2}{(t_s+h)(t_s+2h)}\right).
\tag{10}
```

We verify this improper Riemann-sum limit in three ranges.

* **Small t.** For $0<t_s<\epsilon$, the contribution in (10) is at most $\epsilon/4$, since $0\le g\le 1/4$. The integral over $(0,\epsilon)$ has the same bound. No convergence of the oscillatory integrand at zero is needed.
* **Compact middle range.** For fixed $0<\epsilon<R$, the arguments in (10) converge uniformly to $2/t_s^2$ on $[\epsilon,R]$. The Lipschitz property of $g$ makes the summands converge uniformly there. The resulting ordinary Riemann sums converge to the integral over $[\epsilon,R]$.
* **Large t.** Since $g(y)\le y^2$, the summands are bounded by $4/t_s^4$. Integral comparison bounds the tail uniformly by $4/[3(R-h)^3]$ when $h<R$; in particular it is $O(R^{-3})$ for $h\le R/2$. The integral tail is at most $4/(3R^3)$.

First let $h$ tend to zero, then $\epsilon$ tend to zero and $R$ tend to infinity. These bounds prove (9), including finiteness of $I$.

## 4. Evaluation of the integral

With $y=2/t^2$,

```math
I=\frac1{\sqrt2}\int_0^\infty g(y)y^{-3/2}\,dy.
\tag{11}
```

The absolutely and uniformly convergent Fourier series of the periodic squared-distance function is

```math
g(y)=\frac1{12}
+\frac1{\pi^2}\sum_{k=1}^\infty
\frac{(-1)^k\cos(2\pi k y)}{k^2}
=\frac1{\pi^2}\sum_{k=1}^\infty
\frac{(-1)^{k+1}\bigl(1-\cos(2\pi k y)\bigr)}{k^2}.
\tag{12}
```

The coefficients follow by integrating $y^2$ on $[-1/2,1/2]$ twice by parts. The second form uses the first at $y=0$ and is the appropriate one for (11); the constant term must not be integrated separately against $y^{-3/2}$.

For every $a>0$,

```math
J(a):=\int_0^\infty(1-\cos(ay))y^{-3/2}\,dy
=\sqrt{2\pi a}.
\tag{13}
```

One fully positive-integral derivation uses

```math
y^{-3/2}=\frac1{\Gamma(3/2)}\int_0^\infty r^{1/2}e^{-ry}\,dr.
```

Tonelli's theorem applies, because $1-\cos(ay)\ge 0$, and the inner $y$-integral is

```math
\int_0^\infty e^{-ry}(1-\cos(ay))\,dy
=\frac{a^2}{r(r^2+a^2)}.
```

Thus

```math
J(a)=\frac{\sqrt a}{\Gamma(3/2)}
\int_0^\infty\frac{r^{-1/2}}{1+r^2}\,dr
=\frac{\sqrt a}{\sqrt\pi/2}\frac{\pi}{\sqrt2}
=\sqrt{2\pi a}.
```

Here the last integral follows by the substitution $r=t^2$ and the elementary integral of $1/(1+t^4)$ over the positive half-line.

The interchange of (12) with (11) is absolutely justified, despite the alternating coefficients, since

```math
\sum_{k=1}^\infty\frac1{\pi^2k^2}
\int_0^\infty(1-\cos(2\pi k y))y^{-3/2}\,dy
=\frac2\pi\sum_{k=1}^\infty k^{-3/2}<\infty.
\tag{14}
```

Equations (11)–(14) now give

```math
\begin{aligned}
I
&=\frac{\sqrt2}{\pi}
\sum_{k=1}^\infty\frac{(-1)^{k+1}}{k^{3/2}}\\[2pt]
&=\frac{\sqrt2}{\pi}(1-2^{-1/2})\zeta(3/2)\\[2pt]
&=\frac{\sqrt2-1}{\pi}\zeta(3/2).
\end{aligned}
\tag{15}
```

## 5. Conclusion

By (9),

```math
E_\infty\bigl(u(n-1/2)\bigr)
=I\sqrt{u(n-1/2)}+o(\sqrt n)
=I\sqrt u\,\sqrt n+o(\sqrt n).
```

Insert this into (8). The explicitly bounded terms contribute $O(n^{-2})$ to the per-deal value. Since $n(n-1)\sim n^2$,

```math
V_\infty-V(n,\infty)
=I\sqrt u\,n^{-3/2}+o(n^{-3/2}).
```

Substituting (15) proves the stated constant. The positive sign of $C$ also explains the leading finite-deck deficit. The leading term follows from the locally finite scalar objective and the proved energy scaling limit.


## References

1. J. Kulhia and J. Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker*, 4 December 2026. [Zenodo record 24840890](https://zenodo.org/records/24840890), Theorem 45 and Theorem 47(b).
2. C. D. Long, [*Further exact results for finite Newman poker*](newman_extension_notes.md), §§2–3 and §8: lattice objective, completed-square correction, and the preceding order estimate.

The Fourier coefficients and integral identity used to evaluate the constant are derived in Section 4, including the justification for exchanging summation and integration.
