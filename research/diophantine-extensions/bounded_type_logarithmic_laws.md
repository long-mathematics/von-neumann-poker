# Logarithmic laws for bounded-type bets: a transfer theorem and an explicit failure example

These analytic refinements extend the bounded-type lattice results in [Diophantine growth and empirical distributions of pure-strategy loss in finite poker](../../papers/diophantine-distributions/poker_diophantine_distribution.pdf) ([LaTeX source](../../papers/diophantine-distributions/poker_diophantine_distribution.tex)). The first theorem gives a complete criterion for logarithmic convergence in terms of diagonal-lattice occupation measures. The second constructs a bounded-type nonquadratic bet with no logarithmic distribution. Both proofs are analytic; neither uses numerical evidence or a mixing theorem.

The finite-game input and normalization are those of the main manuscript, based on Kulhia and Kuikanmäki, Theorem 15 and Lemma 27 ([source paper](https://zenodo.org/records/24840890)). Use the two-player distinct-card game with one fixed positive bet and no raises. Let $V(n)$ be the mixed-strategy value and $V_1(n)$ the first player's best guaranteed value under a pure-strategy restriction. Fix a positive irrational bet $b$, and set

```math
\alpha=\frac b{b+2},\qquad D=(b+1)(b+4),\qquad
W_1(n)=n(n-1)(V(n)-V_1(n)),
```

```math
Y_n=\frac{W_1(n)}{n^{2/3}},\qquad
P_N=\frac1{N-1}\sum_{n=2}^N\delta_{Y_n}.
```

Throughout Theorems 1 and 2, $\alpha$ has bounded partial quotients. Put

```math
L_\alpha=\lbrace (t,\alpha t-p):p,t\in\mathbb Z\rbrace ,\quad
g_r=\operatorname{diag}(r^{-1},r),\quad
\Lambda_R=g_RL_\alpha,
```

and

```math
F_b(x,y)=Ax^2+B y_++C y_-,\quad
A=\frac{bD}{(b+2)^2},\quad
B=\frac{(b+2)^2}{D},\quad C=bB.
```

Here $y_+=\max(y,0)$ and $y_-=\max(-y,0)$. For a unimodular lattice $\Lambda$, let $\mu_\Lambda$ be the law of $\min_{v\in\Lambda+U}F_b(v)$ for uniform $U$ modulo $\Lambda$. All laws in this note use the **same fixed bet $b$**, including the auxiliary periodic lattices used in Theorem 2.

The main manuscript proves that $\lbrace \Lambda_R:R\ge1\rbrace$ has compact closure, that $Y_n$ is bounded, and that $\Lambda\mapsto\mu_\Lambda$ is weakly continuous. Its prefix-cluster theorem states that

```math
\Lambda_{N_j^{1/3}}\longrightarrow\Lambda
\quad\Longrightarrow\quad
P_{N_j}\Longrightarrow\nu_\Lambda,
\qquad
\nu_\Lambda=\int_0^1\mu_{g_{s^{1/3}}\Lambda}\,ds.
\tag{1}
```

These are the only asymptotic poker inputs below. The proof of (1) already contains the moving-basis Fourier estimate; it need not be repeated.

## 1. Complete bounded-type logarithmic transfer

Define

```math
H_N=\sum_{n=2}^N\frac1n,\qquad
\mathcal L_N=\frac1{H_N}\sum_{n=2}^N\frac1n\delta_{Y_n},
\qquad
\beta_T=\frac1T\int_0^T\delta_{\Lambda_{e^t}}\,dt.
```

Let $K$ be the compact closure of $\lbrace \Lambda_R:R\ge1\rbrace $, and let $\Omega_\alpha$ be its forward limit set.

### Theorem 1

For every bounded continuous $h:[0,\infty)\to\mathbb R$, with $T=\tfrac13\log N$,

```math
\boxed{
\mathcal L_N(h)-
\frac1T\int_0^T\mu_{\Lambda_{e^t}}(h)\,dt
\longrightarrow0.}
\tag{2}
```

Consequently:

1. If $\beta_T\Longrightarrow\eta$, then

   ```math
   \mathcal L_N\Longrightarrow\mathcal M(\eta),
   \qquad \mathcal M(\eta)=\int\mu_\Lambda\,d\eta(\Lambda).
   \tag{3}
   ```

2. The complete cluster set of $\mathcal L_N$ is

   ```math
   \lbrace \mathcal M(\eta):\eta\in\operatorname{Acc}(\beta_T)\rbrace .
   \tag{4}
   ```

   Every such $\eta$ is a probability measure supported on $\Omega_\alpha$ and invariant under every $g_r$.
3. A logarithmic law exists exactly when the set in (4) is a singleton. In particular, unique ergodicity of the compact flow on $\Omega_\alpha$ is sufficient.

We do **not** claim that convergence of $\mathcal L_N$ forces convergence of $\beta_T$. The mixture map $\mathcal M$ has not been proved injective.

### Proof

Fix bounded continuous $h$. Weak continuity of $\Lambda\mapsto\mu_\Lambda$ and bounded convergence in the defining integral show that $\Lambda\mapsto\nu_\Lambda(h)$ is continuous. Equation (1), compactness, and a subsequence contradiction therefore imply the full-sequence estimate

```math
P_N(h)-\nu_{\Lambda_{N^{1/3}}}(h)\longrightarrow0.
\tag{5}
```

Indeed, any hypothetical sequence on which the difference stays bounded away from zero has a further subsequence with convergent lattices. Both terms then converge to the same value by (1).

Write $a_n=h(Y_n)$, $S_m=\sum_{n=2}^m a_n=(m-1)P_m(h)$. Abel summation gives

```math
\sum_{n=2}^N\frac{a_n}{n}
=\frac{S_N}{N}+\sum_{m=2}^{N-1}\frac{S_m}{m(m+1)}.
```

Since

```math
\frac{m-1}{m(m+1)}=\frac1m-\frac{2}{m(m+1)},
```

and $h$ is bounded, this implies

```math
\mathcal L_N(h)
=\frac1{\log N}\sum_{m=2}^N\frac{P_m(h)}m+o(1)
=\frac1{\log N}\sum_{m=2}^N
 \frac{\nu_{\Lambda_{m^{1/3}}}(h)}m+o(1).
\tag{6}
```

The last step uses (5) and the elementary fact that logarithmic means of a bounded sequence tending to zero also tend to zero.

The function $t\mapsto\nu_{\Lambda_{e^t}}(h)$ is uniformly continuous for $t\ge0$. This follows from continuity on the compact lattice family and uniform continuity of the action of $g_{e^u}$ for small $u$. Thus the logarithmic Riemann sums in (6) may be replaced by integrals: the interval lengths $\tfrac13\log(1+1/m)$ tend to zero, and the difference between $1/m$ and $\log(1+1/m)$ is summable. Hence

```math
\mathcal L_N(h)
=\frac1T\int_0^T\nu_{\Lambda_{e^t}}(h)\,dt+o(1),
\qquad T=\tfrac13\log N.
\tag{7}
```

Set $M(t)=\mu_{\Lambda_{e^t}}(h)$, defined also for negative $t$. The boundedness $|M(t)|\le\Vert h\Vert _\infty$ holds on the whole real line. Changing variables $s=e^{-3u}$ gives the exact identity

```math
\nu_{\Lambda_{e^t}}(h)
=\int_0^\infty 3e^{-3u}M(t-u)\,du.
\tag{8}
```

For any $u\ge0$, translation of an interval yields

```math
\left|\int_0^T M(t-u)\,dt-\int_0^T M(t)\,dt\right|
\le2\Vert h\Vert _\infty u.
```

Fubini and $\int_0^\infty 3u e^{-3u}\,du=1/3$ show that the integrals of the two sides of (8) over $[0,T]$ differ by at most $2\Vert h\Vert _\infty/3$. Dividing by $T$ in (7) proves (2).

The occupation measures lie in the compact space of probabilities on $K$. Their subsequential limits are supported on the forward limit set: every neighborhood of that set contains the entire orbit after a finite time. For fixed $v\in\mathbb R$, translating the time interval changes occupation averages of a bounded test function by at most $2|v|\Vert f\Vert _\infty/T$; hence all occupation limits are flow-invariant.

The map $\eta\mapsto\mathcal M(\eta)$ is weakly continuous, because $\Lambda\mapsto\mu_\Lambda(h)$ is continuous on $K$. Equation (2) proves (3) and both inclusions in (4), using subsequence compactness for one inclusion. Continuous time and integer endpoints have the same cluster set here: choose $N=\lfloor e^{3T}\rfloor$, so $\tfrac13\log N-T\to0$. The final criterion follows. $\square$

## 2. Explicit bounded-type bets with no logarithmic distribution

Let

```math
L_j=2^{2^j},\qquad K_j=\sum_{i=1}^jL_i,
```

and define $\alpha=[0;a_1,a_2,\ldots]$ by alternating constant blocks:

```math
a_k=\begin{cases}
1,&K_{j-1}<k\le K_j\text{ and }j\text{ is odd},\\
2,&K_{j-1}<k\le K_j\text{ and }j\text{ is even}.
\end{cases}
\tag{9}
```

Put $b=2\alpha/(1-\alpha)>0$. This is a bounded-type nonquadratic irrational bet. Nonquadraticity follows because there are arbitrarily long runs of each digit, so the continued fraction is not eventually periodic.

### Theorem 2

For the bet in (9), $\mathcal L_N$ does not converge weakly. More precisely, let $q_k$ denote the convergent denominators of $\alpha$, and set

```math
N_j=q_{K_j}^{\,3}.
```

Then odd and even $j$ give two distinct limiting laws,

```math
\mathcal L_{N_j}\Longrightarrow
\begin{cases}\overline\mu_1,&j\text{ odd},\\
\overline\mu_2,&j\text{ even},\end{cases}
\tag{10}
```

where the explicit periodic-law averages $\overline\mu_d$ are defined below. In particular, there is a positive threshold $z$ for which $\lbrace n:Y_n\le z\rbrace $ has no logarithmic density.

### Exact continued-fraction cross-section

Use the standard convergents $p_k/q_k$, with $p_0/q_0=0/1$. Write

```math
x_k=[a_{k+1};a_{k+2},\ldots],\qquad
y_k=\frac{q_{k-1}}{q_k}=[0;a_k,a_{k-1},\ldots,a_1].
```

The elementary convergent identities give

```math
q_k\alpha-p_k=\frac{(-1)^k}{q_k(x_k+y_k)},\qquad
q_{k-1}\alpha-p_{k-1}=-x_k(q_k\alpha-p_k).
```

Thus $\Lambda_{q_k}$ has basis

```math
\left(1,\frac{(-1)^k}{x_k+y_k}\right),\qquad
\left(y_k,\frac{(-1)^{k+1}x_k}{x_k+y_k}\right).
\tag{11}
```

Define $\Gamma(x,y)$ to be the lattice with basis

```math
\left(1,\frac1{x+y}\right),\qquad
\left(y,-\frac{x}{x+y}\right).
```

The determinant is $-1$, so this is a unimodular lattice as an unoriented set. Equation (11) is $\Gamma(x_k,y_k)$ or its vertical reflection, according to parity.

Vertical reflection does not change the law $\mu$. Indeed, for $R_x(x,y)=(-x,y)$ and $R_y(x,y)=(x,-y)$, lattice symmetry gives $R_y\Lambda=R_x\Lambda$, and $F_b\circ R_x=F_b$. The maps $R_x,R_y$ also commute with $g_r$. Therefore parity may be suppressed when evaluating the laws.

The exact time from denominator $q_k$ to $q_{k+1}$ is

```math
\ell_k=\log\frac{q_{k+1}}{q_k}=\log(a_{k+1}+y_k).
\tag{12}
```

For digits in $\lbrace 1,2\rbrace $, after the harmless initial index,

```math
\frac13\le y_k\le1,\qquad
\log(4/3)\le\ell_k\le\log3.
\tag{13}
```

For any bounded continuous $h$, equations (11)–(12) give the exact block identity

```math
\int_{\log q_k}^{\log q_{k+1}}
 \mu_{\Lambda_{e^t}}(h)\,dt
=\int_0^{\ell_k}
 \mu_{g_{e^u}\Gamma(x_k,y_k)}(h)\,du.
\tag{14}
```

### The two limiting periodic laws

For $d=1,2$, put

```math
\rho_d=\frac{d+\sqrt{d^2+4}}2,\qquad
s_d=\sqrt{d^2+4},\qquad
\Gamma_d=\Gamma(\rho_d,\rho_d^{-1}).
```

Thus $\Gamma_d$ has basis

```math
v_1=(1,1/s_d),\qquad
v_2=(\rho_d^{-1},-\rho_d/s_d).
\tag{15}
```

Since $\rho_d^2=d\rho_d+1$, one checks directly that

```math
g_{\rho_d}v_1=R_yv_2,\qquad
g_{\rho_d}v_2=R_y(v_1-dv_2).
```

Consequently $g_{\rho_d}\Gamma_d=R_y\Gamma_d$, and the laws are periodic in log scale with period $\log\rho_d$. Define

```math
\overline\mu_d=
\frac1{\log\rho_d}
\int_0^{\log\rho_d}\mu_{g_{e^u}\Gamma_d}\,du.
\tag{16}
```

Again, the cost coefficients in (16) are those of the single bet constructed in (9); they are not changed to match the periodic continued fraction.

### Quantitative shadowing and domination of the last block

Continued fractions whose first $M$ digits agree differ by at most $C\theta^M$ for some absolute $\theta<1$ on the digit alphabet $\lbrace 1,2\rbrace $. This is the standard cylinder-length estimate $O(q_M^{-2})$, together with Fibonacci growth of $q_M$.

Choose $M_j\to\infty$ with $M_j/L_j\to0$, for example $M_j=\lfloor\sqrt{L_j}\rfloor$. If index $k$ is at least $M_j$ positions from both ends of the $j$-th constant digit block, then

```math
x_k=\rho_d+O(\theta^{M_j}),\qquad
y_k=\rho_d^{-1}+O(\theta^{M_j}),\qquad
\ell_k=\log\rho_d+O(\theta^{M_j}),
\tag{17}
```

where $d$ is the digit in that block. The past fraction $y_k$ and future fraction $x_k$ both have the required $M_j$ constant initial digits. This explains why both ends are discarded.

All pairs $(x_k,y_k)$, both limiting pairs, and all flow parameters $0\le u\le\log3$ lie in a compact parameter set. Uniform continuity of $\Lambda\mapsto\mu_\Lambda(h)$ therefore gives, uniformly for these interior indices,

```math
\int_0^{\ell_k}\mu_{g_{e^u}\Gamma(x_k,y_k)}(h)\,du
=\int_0^{\log\rho_d}\mu_{g_{e^u}\Gamma_d}(h)\,du+o(1).
\tag{18}
```

The discarded boundary intervals number at most $2M_j+O(1)$, and each has length at most $\log3$, so their total contribution and total time are $o(L_j)$. Equations (14), (17), and (18) show that the time average on the last block tends to $\overline\mu_d(h)$.

Finally, $L_j/K_{j-1}\to\infty$. By (13), all earlier time is at most $K_{j-1}\log3$, whereas the last block has time at least $L_j\log(4/3)$. The ratio of earlier time to last-block time therefore tends to zero. It follows that

```math
\frac1{\log q_{K_j}}
\int_0^{\log q_{K_j}}\mu_{\Lambda_{e^t}}(h)\,dt
\longrightarrow\overline\mu_d(h)
\tag{19}
```

along odd or even $j$, respectively. Applying Theorem 1 at $N_j=q_{K_j}^3$ proves the two convergence statements in (10). It remains to prove the limits are distinct.

### Exact geometric separation of the two laws

Let

```math
K_z=\lbrace F_b\le z\rbrace ,\quad D_1=K_1-K_1,\quad
J=\max_{(x,y)\in D_1}|xy|>0.
\tag{20}
```

The difference body is symmetric in both coordinate axes. The anisotropic scaling identity is

```math
K_z-K_z=\operatorname{diag}(\sqrt z,z)D_1.
\tag{21}
```

For completeness, with $m=\min(B,C)$, $M=\max(B,C)$, the explicit value from the difference-body calculation is

```math
J=\begin{cases}
\displaystyle\frac{2(B+C)^2}{3\sqrt3\,\sqrt A\,(BC)^{3/2}},&M\le3m,\\[6pt]
\displaystyle\frac{32}{27m\sqrt A},&M\ge3m.
\end{cases}
\tag{22}
```

The formulas agree at $M=3m$. Equation (22) is not needed for separation; definition (20) suffices.

A vector $(m+n/\rho_d,(m-\rho_dn)/s_d)$ of $\Gamma_d$ satisfies

```math
xy=\frac{m^2-dmn-n^2}{s_d}.
\tag{23}
```

The numerator is a nonzero integer for $(m,n)\ne(0,0)$, because its two zero slopes are irrational. The value $1$ occurs at $(m,n)=(1,0)$. Hence

```math
\min_{v\in\Gamma_d\setminus\lbrace 0\rbrace }|v_xv_y|=\frac1{s_d}.
\tag{24}
```

By (21), every vector in $K_z-K_z$ has product at most $Jz^{3/2}$. Conversely, if $v_xv_y\ne0$, diagonal flow can bring $v$ to the maximizing product point in the appropriate quadrant when $|v_xv_y|=Jz^{3/2}$. Therefore the minimum, over all phases of the $d$-th periodic orbit, of its first-overlap threshold is exactly

```math
z_{*,d}=\left(\frac1{Js_d}\right)^{2/3}.
\tag{25}
```

The minimizing phase can be reduced to $[0,\log\rho_d]$ because of the reflection-periodicity proved above. Formula (24) ensures the arithmetic minimum is attained.

Since $s_2=\sqrt8>\sqrt5=s_1$,

```math
z_{*,2}<z_{*,1}.
```

Fix any $z$ strictly between these two exact numbers. For every phase of $\Gamma_1$, the body $K_z$ projects injectively up to its boundary onto the lattice torus; its CDF is therefore its area. For $\Gamma_2$, the chosen $z$ is strictly above the minimum first-overlap threshold. By continuity, an open interval of phases has a positive-area overlap, and on those phases the projected area is strictly smaller than the area of $K_z$. At all phases projected area is at most body area. Consequently

```math
\boxed{
\overline\mu_2([0,z])
<\operatorname{area}(K_z)
=\overline\mu_1([0,z]).}
\tag{26}
```

Here

```math
\operatorname{area}(K_z)
=\frac{4(B+C)}{3BC\sqrt A}z^{3/2}
=\frac{4(b+1)\sqrt D}{3b^{3/2}(b+2)}z^{3/2}.
```

This uses precisely the first-overlap geometry proved in the main manuscript. Positivity of overlap follows from strict nesting of the convex sublevel bodies; continuity of the phase threshold follows from a locally finite minimum over lattice vectors.

Every local law $\mu_\Lambda$ has no atoms: in a fixed fundamental parallelogram, a level set of the minimum is contained in finitely many translates of the planar curves $\lbrace F_b=z\rbrace $, each of area zero. The mixtures $\overline\mu_d$ are also atomless. Thus (10) gives distinct subsequential limits even for the CDF at the fixed $z$ in (26). This proves the failure of a logarithmic density and completes Theorem 2. $\square$

## 3. Consequences and remaining questions

The quadratic logarithmic law extends to every bounded-type diagonal orbit with a convergent occupation measure, and in particular whenever the flow on its forward limit set $\Omega_\alpha$ is uniquely ergodic. The explicit construction above proves that bounded partial quotients alone do not guarantee logarithmic convergence. Thus a blanket extension from quadratic to all bounded-type bets is false.

The exact criterion is the occupation-measure mixture criterion (4), not convergence of the occupation measures themselves unless injectivity is separately established.

The following questions remain open in these notes:

- An almost-everywhere logarithmic law equal to the Haar-random affine-lattice law. Horospherical Birkhoff genericity supplies the natural lattice limit. Extending the poker transfer outside compact lattice families still requires a compact-truncation argument controlling cusp blocks and the moving-basis Fourier errors. Weak convergence of the lattice occupation measures alone does not establish the required finite-game comparison or translation averaging.
- Full explicit CDFs and moments of the quadratic periodic averages. Their compact supports eliminate cusp integrability issues; exact Voronoi/overlap decomposition and certified algebraic integration are natural computational targets.
- Unbounded moments of an eventual Haar mixture. These need separate tail estimates and uniform integrability; weak convergence for bounded continuous tests does not supply them.

A candidate dynamical input for the almost-everywhere problem is Omri Solan and Andreas Wieser, [*Birkhoff generic points on curves in horospheres*](https://arxiv.org/abs/2301.10671), especially the introduction and Theorem 1.10. Applying such genericity to the poker observable requires the additional transfer argument described above. This result is not used in Theorems 1 or 2.


## References and dependencies

1. J. Kulhia and J. Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker*, 4 December 2026. [Zenodo record 24840890](https://zenodo.org/records/24840890), Theorem 15 and Lemma 27.
2. C. D. Long, *Diophantine growth and empirical distributions of pure-strategy loss in finite poker*. [Manuscript](../../papers/diophantine-distributions/poker_diophantine_distribution.pdf), §7: compact bases, affine reduction, the prefix-cluster theorem, and first-overlap geometry.
3. G. H. Hardy and E. M. Wright, *An Introduction to the Theory of Numbers*, 6th ed., revised by D. R. Heath-Brown and J. H. Silverman, Oxford University Press, 2008, Chapters X–XI: continued fractions, convergent identities, and quadratic irrationality.

The [quadratic-bet notes](../quadratic-bets/quadratic_bet_distribution_theorem.md) give the periodic special case and its arithmetic refinements. The [metric extensions](metric_extensions.md) address growth envelopes and Hausdorff dimensions; those are distinct from the logarithmic distribution considered here.
