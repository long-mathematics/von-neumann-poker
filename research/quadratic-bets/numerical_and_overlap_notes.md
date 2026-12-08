# Quadratic-bet loss: numerical evidence and an exact geometric certificate

Prepared December 5, 2026. Source: Kulhia and Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker*, Theorem 15 and Lemma 27, https://zenodo.org/records/24840890.

## Scope

The computation concerns the single fixed-bet game, not the multiple-integer-bet Newman model. The mathematical asymptotic theorem transferring affine-lattice phase laws to the sequence is proved separately. Here the numerical sweep illustrates the result, and the small exact certificate proves that two local phase laws really differ for bet sqrt(2).

The preserved runs were produced in the original research environment; see the repository provenance record. The C++ sweep uses long double arithmetic. It is not an interval-enclosed numerical proof.

## Stable proxy and a streaming convex hull

Let b=sqrt(2), D=(b+1)(b+4), c=n-1/2, and for a strip pair (p,t) put

- sigma=bt-(b+2)p, with -(b+2)<=sigma<=b;
- s=max(-sigma,0);
- m=p+(b+2)t;
- E(p,t)=p(2n-1-m)-s(n-p-t).

For fixed p,t this is an affine function of n:

```math
E_{p,t}(n)=a_{p,t}n+d_{p,t},\qquad
 a_{p,t}=\begin{cases}2p,&\sigma\ge0,\\b(t-p),&\sigma<0,\end{cases}
```

```math
d_{p,t}=-p-pm+s(p+t).
```

For each t, the only possible p are floor(alpha*t) and ceil(alpha*t), where alpha=b/(b+2)=sqrt(2)-1; the strip test discards some floor choices. In each of the positive/negative sigma streams, slopes are nondecreasing. Merging the two streams and maintaining their upper convex hull takes O(N) arithmetic operations. This is the implementation in [quadratic_loss_probe.cpp](quadratic_loss_probe.cpp).

The program includes the never-bet line E=0. It checks that the maximizing hull profile satisfies p+t<=n at every queried n. No infeasible maximizing profile occurred for any n<=40,000,000. This matters because lines are initially admitted globally, independently of their per-n feasibility.

The selected profile is evaluated using the stable expression from Lemma 27:

```math
Q=\begin{cases}
b e^2+(b+2)\sigma(c+e),&\sigma\ge0,\\[2pt]
b e^2+bse+b(b+2)sc+Ds/2-(b+1)s^2,&\sigma=-s<0,
\end{cases}
```

where e=c-m. This avoids subtracting two order-n^2 values to recover an order-n^(2/3) difference.

The output quantity is

```math
Z_n=\frac{Q_n}{D n^{2/3}}.
```

The true normalized loss Y_n=W_1(n)/n^(2/3) satisfies, for n>=3,

```math
0\le Z_n-Y_n\le\Delta n^{-2/3},\qquad
\Delta=\frac{3-\sqrt2}{4}+\frac14.
```

At n=2, Y_2=0 and Z_2=b(3/2)^2/(D2^(2/3)). Thus the discrepancy between prefix means is bounded by

```math
0\le\overline Z_N-\overline Y_N
\le\frac{Z_2+3\Delta(N^{1/3}-2^{1/3})}{N-1}.
```

The figure's shaded band shows this analytic correction bound, without enclosing floating-point roundoff. The proxy CDF is labeled explicitly; a mean error bound does not by itself give the same bound on CDF error.

## Observed same-phase subsequences

All n from 2 through 40,000,000 were evaluated. The upper hull contained 158,786 lines. Every selected profile was feasible. An independently enumerated original strip minimization agreed through n=1000, with maximum long-double discrepancy about 1.74e-18.

Let lambda=1+sqrt(2). The following cutoffs approximately follow N_k=1000*lambda^(3k):

| N | Mean of Z_n for 2<=n<=N | Proxy CDF at 0.6 |
|---:|---:|---:|
| 197,995 | 0.391159795977 | 0.841500247482 |
| 2,786,000 | 0.391191076456 | 0.841652132682 |
| 39,202,000 | 0.391198061148 | 0.841634657457 |

A different phase approximately follows N_k=4000*lambda^(3k):

| N | Mean of Z_n for 2<=n<=N | Proxy CDF at 0.6 |
|---:|---:|---:|
| 791,980 | 0.387376838568 | 0.865871443561 |
| 11,144,001 | 0.387348098939 | 0.865935211773 |

The last displayed proxy means differ by about 0.00385. Their analytic corrections to the true means are bounded by about 1.69e-5 and 3.89e-5, respectively. These finite computations support the phase theorem but are not the proof of persistent oscillation.

The empirical CDF at 0.4 is nearly independent of phase. This is predicted by the exact area formula below, before the first translated-body overlap occurs.

## An exact two-phase certificate

Use the covolume-one lattice

```math
L=\left\{\left(\frac{p+(1+\sqrt2)t}{2\sqrt2},\ (\sqrt2-1)t-p\right):p,t\in\mathbb{Z}\right\}.
```

Write g_r(x,y)=(x/r,ry), A=3-sqrt(2), B=(2+3sqrt(2))/7, and

```math
F(x,y)=Ax^2+B(y_++\sqrt2\,y_-),\qquad K_z=\{F\le z\}.
```

For a Haar-uniform translation of g_rL, the CDF of the minimum of F is the area of the image of K_z in R^2/g_rL. If no nonzero lattice translate overlaps K_z in positive area, it equals

```math
|K_z|=\frac{4(1+b)}{3bB\sqrt A}z^{3/2}.
```

Once a translate overlaps in positive area, the CDF is strictly smaller than |K_z|.

For a displacement (u,v), write u=|u| and v=|v|. The least z for which (u,v) belongs to K_z-K_z is

```math
\rho(u,v)=\begin{cases}
\dfrac{bBv}{b+1}+\dfrac{Abu^2}{(b+1)^2},
& Bv\ge\dfrac{Au^2(b-1)}{b+1},\\[6pt]
\dfrac{(Au^2+Bv)^2}{4Au^2},&\text{otherwise},
\end{cases}
```

with the first expression valid also when u=0. This follows by maximizing the vertical fiber of K_z-K_z. The unconstrained maximizing horizontal split is -bu/(b+1); otherwise the maximizing split meets a horizontal endpoint of K_z.

Choose the rational test level z=47/100. To locate the first overlap rigorously, bound all displacements for every z<=1/2. They satisfy

```math
|u|<9/8,\qquad |v|<1.
```

The exact inequalities behind these bounds are

```math
4(1/2)< A(9/8)^2,\qquad (1/2)(b+1)/(bB)<1.
```

At both phases r=1 and r=sqrt(2), the inverse coordinate equations

```math
t=ru+\frac{v}{2\sqrt2\,r},\qquad
p=(\sqrt2-1)t-\frac vr
```

then imply |p|<2 and |t|<2. Only the eight nonzero pairs in {-1,0,1}^2 need to be checked.

The exact first-overlap values are

```math
\rho_1=\frac{10-6\sqrt2}{7}+\frac{3\sqrt2-2}{8}
=0.496718460998686\ldots>47/100,
```

```math
\rho_{\sqrt2}=\frac{10\sqrt2-12}{7}+\frac{3\sqrt2-2}{16}
=0.446184417763662\ldots<47/100.
```

Both minima are attained by the pair p=0,t=1 and its negative. Therefore the phase-1 CDF at 47/100 equals the area, approximately 0.653060720015, while the phase-sqrt(2) CDF is strictly smaller. This proves that the local phase law is nonconstant without relying on the 40-million-deck sweep.

[sqrt2_overlap_certificate.py](sqrt2_overlap_certificate.py) checks all these comparisons with fractions.Fraction arithmetic in Q(sqrt(2)). Sign decisions are exact comparisons of rational squares; floating-point numbers appear only in the displayed decimal summaries. [sqrt2_overlap_certificate.json](sqrt2_overlap_certificate.json) preserves its successful output.

## Reproduction

Compile and run the sweep:

```bash
g++ -O3 -std=c++17 quadratic_loss_probe.cpp -o quadratic_loss_probe
./quadratic_loss_probe 40000000 > sqrt2_40m.json
```

The second command-line argument `phi` selects the golden-ratio bet, but the displayed evidence here is only for sqrt(2). Cutoff-marker phases in the code are tailored to sqrt(2); do not interpret them as golden-ratio phase periods.

Check the exact geometric certificate:

```bash
python3 sqrt2_overlap_certificate.py
```

Reproduce the research figure from the preserved JSON, without rerunning the sweep:

```bash
python3 plot_oscillation.py
```

This last command requires NumPy and Matplotlib and creates PNG and PDF figures. The C++ sweep uses no third-party libraries, and the exact certificate uses only the Python standard library.
