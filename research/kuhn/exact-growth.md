# The exact upper growth exponent in finite Kuhn poker

9 December 2026

In the two-player Kuhn game with $n$ distinct cards dealt without replacement, each player antes one and either player may open for the same fixed bet $b\gt 0$. Let $W_1(n)=n(n-1)(V(n)-V_1(n))$, the first player's loss over the ordered deals when required to use a pure strategy. The opponent can optimize separately after an opening bet and after a check.

**Theorem.** For every irrational $b\gt 0$, put $\mu(b)=\sup\lbrace \nu: |b-p/q|\lt q^{-\nu}\text{ for infinitely many reduced }p/q\rbrace$. Then $W_1(n)=o(n)$ and

```math
\limsup_{n\to\infty}\frac{\log(1+W_1(n))}{\log n}
=\frac{2(\mu(b)-1)}{2\mu(b)-1},\qquad
\liminf_{n\to\infty}\frac{\log(1+W_1(n))}{\log n}=0.
```

The fraction on the right is interpreted as $1$ when $\mu(b)=\infty$. This is the exponent in the von Neumann game. For example, a bet with $\mu(b)=2$ has exponent $2/3$, and a bet with $\mu(b)=3$ has exponent $4/5$. A uniform bound at the endpoint $2/3$ holds exactly when $b/(2+b)$ has bounded partial quotients.

## 1. A two-sided estimate from the Kuhn game

Put $\alpha=b/(2+b)$, $s=2/((1+b)(2+b))$, and $h_n=s(n-1)$. Write $\lVert x\rVert$ for distance to the nearest integer. The minimum below measures the displacement of the high opening count and its mismatch with the low opening count.

```math
F_n=\min_{H\in\mathbb Z}\left((H-h_n)^2+n\lVert\alpha H\rVert\right).
```

**Claim.** For all sufficiently large $n$, $1+W_1(n)\asymp_b 1+F_n$. The comparison constants depend only on $b$.

For one direction let $E=W_1(n)$ and choose an optimal pure plan. The earlier mismatch and localization bounds give a high opening count $H$ and a low opening count $L$ satisfying $|H-h_n|\ll_b 1+\sqrt E$ and $|\alpha H-L|\ll_b E/n$ whenever $E\le c_b n/2$, where $c_b$ is the constant in the mismatch bound. Substituting $H$ gives $F_n\ll_b 1+E$. For larger $E$, take an integer nearest $h_n$ to get $F_n\le 1/4+n/2\ll_b E$ for large $n$. These bounds apply to all choices of which checked cards call. [Kuhn loss note, §§1–2](irrational-loss.md)

For the reverse inequality, choose a minimizer $H$ in $F_n$, write $r=H-h_n$, and take $L$ nearest $\alpha H$. The elementary upper bound just used gives $|r|\le\sqrt{1/4+n/2}$. We show that the following pure plan costs at most $O_b(1+r^2+n\lVert\alpha H\rVert)$ uniformly throughout this range.

Write $d_1,d_2$ for the finite equilibrium's lower and upper thresholds for betting after a check. Set $J=d_2-d_1-1$, $T=n-d_2$, $Q=T-H$. As in the bounded-subsequence construction, open the lowest $L$ and the highest $H$ ranks. Of the other cards, check-call with the highest $Q$ strictly between $d_1,d_2$, with $d_2$ itself, and with the lowest $Q$ strictly above $d_2$. Check-fold the rest. The plan fits uniformly for large $n$. Indeed,
$J=\alpha(n-1)+O(1)$, $T=(n-1)/(1+b)+O(1)$, and $Q=J/(1+b)-r+O_b(1)$. Each of $L,H,Q,J-Q$ has positive linear leading term. So does $d_1-L$, with coefficient $b^2/((1+b)(2+b)^2)$. Every action used is best against the reference equilibrium at its own card. [Equilibrium and block identities](irrational-loss.md#4-a-bounded-subsequence) · [Kulhia–Kuikanmäki, Theorem 2 and Lemma 14](https://zenodo.org/records/24950569)

The opponent can gain at most $n(2+b)\lVert\alpha H\rVert$ by changing calls against openings. The change in Player 1's payoff when the opponent bets after a check is zero at $d_2$ and equals $u=(2+2b)Q+b-2J=-(2+2b)r+O_b(1)$ at $d_1$. At distance $i$ on the adjacent folding blocks, the corresponding values are $u-2i$ to the left and $u+2i$ to the right. The outer low plateau is negative for large $n$ because $d_1-L$ grows linearly while $u=O_b(\sqrt n)$. At the other boundary the values are $2bi$ to the left, $-2bi$ to the right, and negative on the outer high plateau. These signs make the reference action optimal there.

Only one of the two ramps adjacent to $d_1$ can have the wrong sign. Including the fractional decision at $d_1$, the opponent's gain from changing post-check actions is at most

```math
|u|+\sum_{i\ge 1}(|u|-2i)_+\ \le\ |u|+\frac{u^2}{4}\ \ll_b\ 1+r^2 .
```

Here $x_+=\max(x,0)$, and the inequality follows by integrating the decreasing summand from zero. Adding the two gains proves $W_1(n)\ll_b 1+F_n$. This step allows a growing displacement $r$ in the pure plan. The bounded-subsequence construction needed only a bounded displacement.

## 2. Convergent denominators give matching scales

Write $p/q=p_k/q_k$ for a continued-fraction convergent to $\alpha$, and $Q=q_{k+1}$ in the rest of the note. We use $1/(q+Q)\lt |q\alpha-p|\lt 1/Q$. In any block $a,\dots,a+q-1$ the numbers $\alpha(a+j)$ are within $1/Q$ modulo one of the translated grid $\alpha a+jp/q$. One is within $1/(2q)+1/Q$ of an integer. Use the block ending at $\lfloor h_n\rfloor$ in the definition of $F_n$. This gives, for every convergent denominator $q$ and every sufficiently large $n$,

```math
W_1(n)\ll_b 1+q^2+n/q. \tag{1}
```

Holding $q$ fixed, dividing by $n$, and then letting $q$ grow proves $W_1(n)=o(n)$.

For the lower bound set $N=qQ^2$ and $\delta=q\alpha-p$. For any integers $H,L$ the difference $q(\alpha H-L)-\delta(H-h_n)$ belongs to $\mathbb Z+\delta h_n$. Taking the minimizing $H$ and nearest $L$ in $F_n$ therefore gives

```math
\lVert\delta h_n\rVert \ \le\ q F_n/n+\sqrt{F_n}/Q. \tag{2}
```

There is an integer $n\in[N,2N]$ with $\lVert\delta h_n\rVert\ge1/4$ for every sufficiently large $k$. The phase has step of absolute size $s|\delta|$, which tends to zero, and traverses distance $Ns|\delta|\ge sN/(q+Q)\to\infty$ across the interval. It therefore crosses a half-integer and has a sampled value within one step of it. At such a deck (2) implies $F_n\ge cQ^2$ for an absolute $c\gt 0$, since otherwise its right side is at most $c+\sqrt c$. Conversely, (1) at denominator $Q$ bounds every loss in the interval by $O_b(Q^2)$. By the two-sided estimate, for every sufficiently late consecutive pair,

```math
\max_{qQ^2\le n\le 2qQ^2} W_1(n)\asymp_b Q^2. \tag{3}
```

The grid and determinant arguments are the arithmetic steps of the von Neumann proof. The center $h_n$ and the two-sided estimate in §1 come from the Kuhn game. [Von Neumann manuscript, §§3–5](../../papers/diophantine-distributions/poker_diophantine_distribution.tex)

## 3. Recovering the exponent and its endpoint

Let $\omega=\limsup_k\log q_{k+1}/\log q_k$. Applying (3) along indices approaching $\omega$ gives an upper growth exponent of at least $2\omega/(1+2\omega)$, including the limit $1$ for $\omega=\infty$. If $\omega$ is finite, fix $\tau\gt \omega$. For large $n$ take the first convergent denominator $Q$ above $n^{1/(1+2\tau)}$. Its predecessor $q$ lies below or at that threshold, so $Q\le q^\tau\le n^{\tau/(1+2\tau)}$ eventually. Formula (1) at $Q$ gives $W_1(n)\ll_{b,\tau} n^{2\tau/(1+2\tau)}$. Let $\tau$ decrease to $\omega$. For infinite $\omega$, sublinearity gives the upper bound $1$.

The standard convergent estimates and Legendre's criterion give $\mu(\alpha)=1+\omega$. The rational map $b\mapsto b/(b+2)$ and its inverse preserve irrationality exponents. In either direction the reduced denominators of close rational approximants change by bounded factors (the possible cancellation divides two), and their approximation errors change by bounded positive factors. This yields the stated formula in terms of $b$. The bounded subsequence in the earlier Kuhn note yields the zero lower exponent. [Continued-fraction details](../../papers/diophantine-distributions/poker_diophantine_distribution.tex) · [Bounded subsequence](irrational-loss.md#4-a-bounded-subsequence)

More precisely, for $2/3\le\gamma\lt 1$ and $a=\gamma/(2(1-\gamma))$,

```math
W_1(n)=O_b(n^\gamma)\quad\Longleftrightarrow\quad q_{k+1}=O_b(q_k^a)
```

with $\gamma$ fixed. Necessity follows by substituting (3) into the proposed bound. For sufficiency, take the first $Q\gt n^{1-\gamma}$. The hypothesis gives $Q\ll n^{a(1-\gamma)}=n^{\gamma/2}$, and (1) applies. Taking $\gamma=2/3$ gives the bounded-partial-quotient criterion. Formula (3) also rules out every power below $2/3$ because $Q\ge q$. For a bet with $\mu(b)=2$ and unbounded partial quotients of $\alpha$, the exponent is exactly $2/3$ and $W_1(n)/n^{2/3}$ is unbounded.
