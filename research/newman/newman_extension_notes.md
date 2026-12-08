# Further exact results for finite Newman poker

Research notes derived during the review of Kulhia and Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker*, December 4, 2026, Zenodo record 24840890.

**Status.** The arguments below are derivations developed in these notes from Theorem 45 of that paper. Their priority has not been checked. They have not been formalized or checked in Lean. The accompanying standard-library Python program checks the new identities and formulas in exact rational arithmetic against the paper's original scalar objective; those tests support, but do not replace, the proofs below.

The results resolve the mathematical questions identified in Chapter 23.4 about the sign, zero set, reflection symmetry and a closed expression for the Newman correction, and give an exact saturation criterion. They also sharpen the convergence of the unlimited-integer-bet finite-deck value to exact order n^{-3/2}.

## 1. Model and notation

There are n >= 2 distinct cards, dealt without replacement. The ante is one. Player 1 checks or chooses a bet in {1,...,b}, where b >= 1 is an integer; Player 2 folds or calls. Write V(n,b) for Player 1's value per deal, and

```math
F_b(n)=n(n-1)V(n,b)
```

for its total over ordered deals.

Throughout these notes, V(n,infinity) means the eventual value as the finite integer bet cap tends to infinity, whose existence follows from the paper's Theorem 47(b). This is the finitely supported strategy interpretation used for that value in the paper's formalization.

For 1 <= s <= b put

```math
T_s=\frac{(s+1)(s+2)}2,\qquad
K_b=\sum_{s=1}^b\frac1{T_s^2},\qquad
u_b=\frac1{1+K_b},\qquad a_b=1-u_b.
```

The continuous-hand value in the paper is a_b. Indeed,

```math
1+K_b=\frac{10}{9}
 +4\sum_{s=1}^{b-1}\frac1{(s+2)^2(s+3)^2}.
```

Define

```math
\phi(z)=z^2-\operatorname{dist}(z,\mathbb{Z})^2
       =\max_{q\in\mathbb{Z}}(2qz-q^2).
```

This is an even, nonnegative, convex piecewise-linear function. It vanishes exactly on [-1/2,1/2], and is nondecreasing on [0,infinity).

## 2. Exact lattice representation

For c=n-1/2,

```math
\boxed{
F_b(n)=\min_{x\in\mathbb{R}}\Psi_{n,b}(x),\qquad
\Psi_{n,b}(x)=\phi(c-x)+\sum_{s=1}^b\phi(x/T_s).
}
\tag{1}
```

### Proof

The paper's Theorem 45 says that the total value is the minimum, for 0 <= m <= 3n, of

```math
W_{n,b}(m)=
\sum_{k=0}^{n-1}
\max\left(0,\ 2k-m,\quad
 \max_{1\le s\le b}\left(\frac{sm}{s+2}-s(2k+1)\right)\right).
```

It also follows directly from the slopes that a minimum is attained in 0 <= m <= 2n-2. Put m=2x.

For a fixed k, the successive differences between the value-bet lines, starting with the zero line, are

```math
\left(\frac{2sx}{s+2}-s(2k+1)\right)
-\left(\frac{2(s-1)x}{s+1}-(s-1)(2k+1)\right)
=\frac{2x}{T_s}-(2k+1).
```

They decrease with s. Hence the maximum of these lines is the sum of their positive successive differences. A positive bluff term 2(k-x) and a positive value-bet term cannot occur simultaneously. For 0 <= x <= n-1, the positive value-bet terms have k < n, so the k-sum can be extended to all nonnegative integers:

```math
\sum_{k\ge0}\left(2y-(2k+1)\right)^+=\phi(y)
\qquad(y\ge0).
```

The bluff sum, after reversing the order of k, is phi(c-x). Therefore W(2x)=Psi(x) on [0,n-1].

This interval restriction can be removed. If x<0, then phi(c-x) >= phi(c), and all other terms are nonnegative, so Psi(x) >= Psi(0). If x>n-1, then

```math
\Psi(x)\ge\sum_s\phi(x/T_s)
\ge\sum_s\phi((n-1)/T_s)=\Psi(n-1).
```

Thus no smaller value occurs outside [0,n-1], proving (1).

## 3. The correction as an envelope of quadratic pieces

Write u=u_b, a=a_b, and define

```math
E_b(x)=\operatorname{dist}(x+1/2,\mathbb{Z})^2
       +\sum_{s=1}^b\operatorname{dist}(x/T_s,\mathbb{Z})^2.
```

Because c=n-1/2, completing the square in (1) gives

```math
\Psi_{n,b}(x)
=a c^2+\frac{(x-uc)^2}{u}-E_b(x).
```

Consequently, with kappa_b(n)=F_b(n)-a n(n-1),

```math
\boxed{
\kappa_b(n)=\frac a4+
\min_{x\in\mathbb{R}}
\left(\frac{(x-u(n-1/2))^2}{u}-E_b(x)\right).
}
\tag{2}
```

This is an exact analogue of the one-bet lattice formula sought in Chapter 23.4.

## 4. A general lattice inequality

Let T_1,...,T_b be any positive integers, let K=sum T_s^{-2}, u=1/(1+K), a=1-u, and let H=lcm(T_1,...,T_b). Then

```math
\boxed{E(x)\ge a/4\quad\hbox{for every real }x,}
\tag{3}
```

with equality exactly when

```math
\boxed{x\equiv u/2\ \hbox{or }-u/2\pmod H.}
\tag{4}
```

### Proof

Choose nearest integers z_0,z_1,...,z_b and write

```math
r_0=x+1/2-z_0,\qquad r_s=x/T_s-z_s.
```

Then |r_0| <= 1/2 and

```math
r_0-T_s r_s=1/2-z_0+T_s z_s\in\mathbb{Z}+1/2.
```

Thus |r_s| >= (1/2-|r_0|)/T_s. Put t=|r_0|. Summing squares yields

```math
E(x)\ge t^2+K(1/2-t)^2
       \ge\frac{K}{4(1+K)}=\frac a4.
```

The second inequality is equality only for t=a/2. Equality in the first requires every r_s to have sign opposite to r_0 and magnitude u/(2T_s). Therefore x-u/2 is a multiple of every T_s, or x+u/2 is a multiple of every T_s. These are precisely (4); conversely those points attain equality.

## 5. Sign, zeros and reflection for every integer bet limit

Assume b>=2, and let L_b be the paper's least positive integer for which

```math
\frac{2u_bL_b}{s+2}\in\mathbb{Z}\quad(1\le s\le b).
```

Then for every n>=2,

```math
\boxed{\kappa_b(n)\le0,}
```

```math
\boxed{\kappa_b(n)=0\iff n\equiv0\text{ or }1\pmod{L_b},}
```

and

```math
\boxed{
\kappa_b(n)=\kappa_b(n')
\quad\text{whenever }n,n'\ge2,\quad n+n'\equiv1\pmod{L_b}.
}
```

The correction is L_b-periodic, as the paper already proves.

### Sign and zero set

Taking x=uc in (2), inequality (3) gives kappa_b(n)<=0. If kappa_b(n)=0, it follows that E_b(uc)=a/4, hence

```math
un\in H\mathbb{Z}\quad\hbox{or}\quad u(n-1)\in H\mathbb{Z}.
\tag{5}
```

Conversely, if x_0=uc is one of the equality points in (3), choose the integer vector attaining E_b(x_0). The corresponding quadratic has its minimum a/4 at x_0, and quadratic coefficient 1/u. Since E_b is the minimum over all such quadratics,

```math
E_b(x)\le a/4+(x-x_0)^2/u.
```

Equation (2) therefore gives kappa_b(n)>=0, proving equality.

It remains to identify the period in (5). For b>=2,

```math
H=\operatorname{lcm}(T_1,\ldots,T_b)
 =\frac12\operatorname{lcm}(3,\ldots,b+2).
```

To see this, let M=lcm(3,...,b+2). Since M is divisible by 4, and consecutive integers are coprime, each T_s divides M/2. Conversely, each k in {3,...,b+2} divides a suitable adjacent product 2T_s, so M divides 2H. Thus equality holds.

Accordingly uL in H Z is equivalent to 2uL divisible by every s+2. Its least positive integer solution is exactly L_b. This proves the stated zero set. For b=1 the same argument gives the one-bet period 10; the definition above using only the single calling threshold would give 5, which is why b=1 must be separated.

### Reflection

E_b is even and H-periodic. Since uL_b is an integer multiple of H, replacing n by n' with n+n'=kL_b+1, and x by kuL_b-x in (2), leaves the minimum unchanged. This proves reflection.

## 6. A four-candidate closed formula

Set

```math
r=\lfloor2u_b(n-1/2)\rfloor,\qquad
x_j=(r+j)/2\quad(j=-1,0,1,2).
```

Then

```math
\boxed{
F_b(n)=\min_{j=-1,0,1,2}
\left[\phi(n-1/2-x_j)
      +\sum_{s=1}^b\phi(x_j/T_s)\right].
}
\tag{6}
```

Equivalently, subtract a_b n(n-1) from the right side to obtain a closed expression for kappa_b(n). Thus the value requires four explicit sums, or O(b) rational arithmetic operations after u_b has been computed.

### Proof

The function E_b is Lipschitz with constant

```math
\Lambda_b=1+\sum_{s=1}^b T_s^{-1}
         =2-\frac2{b+2}<2.
```

This follows because dist(z,Z)^2 has slopes of absolute value at most 1. The one-sided derivatives of the expression minimized in (2) show that every minimizer satisfies

```math
|x-uc|\le u\Lambda_b/2<1.
```

The convex coercive piecewise-linear function Psi has a minimizing breakpoint. All its breakpoints lie in (1/2)Z: the first term breaks at integers x, and the other terms at x=T_s(q+1/2). The four half-integers x_j include every half-integer strictly within distance 1 of uc. Some candidates may be unnecessary, which does not affect the minimum. At least one of them therefore minimizes Psi.

## 7. Exact bet saturation

For b>=1 put

```math
h_b=\frac{T_{b+1}}2=\frac{(b+2)(b+3)}4,
\qquad
Q_b=\sum_{s=1}^b
\frac{\lfloor h_b/T_s+1/2\rfloor}{T_s},
```

```math
\boxed{S_b=1+\lfloor h_b\rfloor+\lfloor Q_b\rfloor.}
```

Then

```math
\boxed{V(n,b)=V(n,\infty)\iff n\le S_b.}
\tag{7}
```

In particular,

```math
\boxed{b_{\rm sat}(n)=\min\{b\ge1:n\le S_b\}.}
```

We use S_b for this new cutoff because the paper already uses N_b for a different pure-equilibrium denominator. The first values of S_b are

```math
4,6,9,12,17,21,26,32,39,46,53,61.
```

### Proof

For x>=0 the terms of Psi with index s>b all vanish exactly when x<=h_b. The minimum can be restricted to [0,n-1], and on this compact interval only finitely many terms of the infinite sum can be nonzero.

The capped and unlimited minimum values agree if and only if some minimizer of the capped objective lies in [0,h_b]. Sufficiency is immediate. For necessity, take an unlimited minimizer. If the two minimum values agree, the capped objective already has its minimum value there and the nonnegative omitted tail must vanish.

By convexity, such a minimizer exists if and only if the right derivative of Psi at h_b is nonnegative. Since

```math
\frac12\phi'_+(z)=\lfloor z+1/2\rfloor,\qquad
\frac12\phi'_-(z)=\lceil z-1/2\rceil,
```

```math
\frac12\Psi'_{n,b,+}(h_b)
=-n+1+\lfloor h_b\rfloor+Q_b.
```

Because n is an integer, nonnegativity is exactly n<=S_b.

The same reasoning shows that a one-step plateau is permanent: if V(n,b)=V(n,b+1), a common minimizer has phi(x/T_(b+1))=0, and hence all subsequent terms vanish there. Thus V(n,b)=V(n,infinity).

### Saturation asymptotic

Let

```math
u_\infty=\frac3{4\pi^2-36}.
```

Since sum T_s^{-1}<1,

```math
|Q_b-h_bK_b|\le\frac12\sum_{s=1}^bT_s^{-1}<\frac12.
```

Also K_infinity-K_b=O(b^{-3}). Hence

```math
S_b=\frac{h_b}{u_\infty}+O(1)
=\frac{b^2+5b+6}{4u_\infty}+O(1).
```

Consequently,

```math
\boxed{
\frac{b_{\rm sat}(n)}{\sqrt n}\longrightarrow
2\sqrt{u_\infty}
=\sqrt{\frac3{\pi^2-9}}.
}
```

The somewhat sharper, but integer-rounded, statement

```math
b_{\rm sat}(n)=2\sqrt{u_\infty n}-\frac52+O(1)
```

also follows. Formula (7) remains the exact result.

## 8. Exact order of approach to the unlimited-bet limit

**Leading constant refinement.** The [exact leading-constant note](newman_leading_constant.md) strengthens the order estimate proved below to

```math
V_\infty-V(n,\infty)\sim
\frac{(\sqrt2-1)\zeta(3/2)\sqrt{u_\infty}}{\pi}\,n^{-3/2}.
```

The original order proof is retained here.

Let

```math
V_\infty=1-u_\infty
=\frac{4\pi^2-39}{4\pi^2-36}.
```

From 0<=E_b(x)<=(b+1)/4 and (2),

```math
-\frac{b+u_b}{4}\le\kappa_b(n)\le0.
\tag{8}
```

Choose any integer b=b(n) satisfying the paper's sufficient saturation condition

```math
(b+1)(b+2)\ge6n
```

and b asymptotic to sqrt(6n), for example the least such integer. Then V(n,infinity)=V(n,b), and

```math
V_\infty-V(n,\infty)
=(u_b-u_\infty)-\frac{\kappa_b(n)}{n(n-1)}.
```

The tail is

```math
u_b-u_\infty
=4u_bu_\infty
\sum_{s=b}^{\infty}\frac1{(s+2)^2(s+3)^2}.
```

Integral comparison gives explicit bounds

```math
\boxed{
\frac{4u_\infty^2}{3(b+3)^3}
\le V_\infty-V(n,\infty)
\le\frac4{3(b+1)^3}
 +\frac{b+1}{4n(n-1)}.
}
\tag{9}
```

Therefore

```math
\boxed{
0<V_\infty-V(n,\infty)=\Theta(n^{-3/2}).
}
```

This improves the paper's general convergence bounds and proves approach from below for every finite deck. It uses only its existing sufficient saturation bound, in addition to the lattice results above; the exact new saturation criterion is not needed for the order estimate.

## 9. Computational interpretation

The paper's direct scalar objective has an n-term sum and many candidate breakpoints. Formula (6) reduces a value computation to four b-term sums. It avoids enumerating a potentially enormous period L_b.

Before the proof of (3) was found, the lattice energy suggested a convex mixed-integer quadratic problem with one continuous variable x and b+1 integer variables z_s. That would have been a natural Gurobi/CPLEX target. The half-integer inequality resolves that optimization analytically.

The right next use of workstation optimization is therefore on remaining families outside these closed formulas: asymmetric player restrictions, arbitrary finite betting trees with raises, decks with repeated ranks and small bets, and other dependent hand distributions. The new formulas provide exact benchmark values and certificates for those investigations.

## 10. Verification performed

The companion newman_extension_check.py uses Python's Fraction, integer floor and lcm only. It compares:

1. The lattice identity against Theorem 45's direct maximum-of-actions objective.
2. The four-candidate expression against exact minimization of the original objective.
3. The sign, equality and reflection formulas on additional arithmetic cases.
4. The saturation threshold at both sides of each cutoff, using the paper's independently proved sufficient saturation bound to compute the unlimited value.

These are reproducible exact checks. They are not a Lean formalization or a literature priority audit.
