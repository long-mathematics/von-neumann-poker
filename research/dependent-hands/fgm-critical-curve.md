# The unique negative-FGM transition for every bet

**Research draft, 9 December 2026.** For every $b>0$ there is exactly one $q_c(b)\in(\sqrt2-1,1)$ at which the lowest hand changes its equilibrium action for the FGM density $1-q(1-2x)(1-2y)$. The curve is real analytic, its derivative is strictly negative, and

```math
\lim_{b\downarrow0}q_c(b)=1,\qquad
\lim_{b\to\infty}q_c(b)=\sqrt2-1 .
```

The lowest hands bet for $0<q\le q_c(b)$ and check for $q>q_c(b)$, with the equality convention of source Theorem 40(d). This resolves the single-transition question in §23.3. The proof uses exact elimination and rational interval certificates in addition to the [existence proof and endpoint equations](negative_fgm_transition.md). [Source, Theorem 40 and §23.3](https://zenodo.org/records/24840890)

## 1. The two possible degeneracies

Use $\alpha=b/(b+2)\in(0,1)$, $v=qd$, where $d$ is the calling threshold making hand zero indifferent, and $a,z$ are the sizes of the low and high betting intervals there. Denote the three polynomials from the [endpoint equations](negative_fgm_transition.md#2-three-polynomial-equations-for-a-critical-parameter) by $A,U,Z$. At every physical transition they vanish and satisfy

```math
0<v<1,\qquad v^2\le\alpha,\qquad 0<a,z<1/2,\qquad (1+v)z<1-\alpha.
```

Here $A_a=v(1+v)^2(4a-3)<0$. At a root of $U$, its derivative $U_z$ is positive: divide its equation by the positive factor $2(1+v)(1-v+2vz)$. Its left side then is the product of $z/(1-v+2vz)$ and $\alpha-v^2+v(1+v)z(3-2z)$, and its right side is independent of $z$. Both factors increase strictly with $z$ on the physical range and are positive at the root. Thus $A=U=0$ determine $a,z$ analytically as local functions of $(\alpha,v)$. With these substitutions write $B(\alpha,v)=Z(\alpha,v,a,z)$. A multiple root in $v$ would have $B_v=0$.

Write $P(\alpha,v)$ for the [retained eliminant](fgm_critical_polynomial.txt) whose derivation is verified by the [earlier checker](verify_fgm_b1_b2.py). In a physical neighborhood it is an analytic multiple of $B$. Indeed the univariate resultant is a polynomial combination of the two polynomials being eliminated (by the adjugate of the Sylvester matrix). Applying this twice writes $16v^7(1+v)^8(\alpha+v)^2 P$ as a polynomial combination of $A,U,Z$. Substitution leaves only the $Z$ term and the prefactor is nonzero. In particular $B=B_v=0$ implies $P=P_v=0$.

A regular critical curve has $B=0$ and $B_v\ne0$. For $q=v(1+v)/(\alpha+v)$, define the directional derivative

```math
T=(\alpha+2\alpha v+v^2)\,\partial_\alpha+v(1+v)\,\partial_v .
```

This nonzero vector is tangent to a level set of $q$. At a stationary point of $q$ along a regular critical curve, $TB=0$ and $TP=0$. Thus the first degeneracy projects to the roots of $\operatorname{Res}_v(P,P_v)$, and the second to those of $\operatorname{Res}_v(P,TP)$.

## 2. Finite certificates

The [all-bet checker](verify_fgm_all_bets.py) reconstructs both resultants and uses exact rational Sturm counts on their irreducible factors. In the following table, an entry $k$ denotes the isolating interval $[k/10^6,(k+1)/10^6]$ for $\alpha$. Each listed interval contains exactly one distinct real root of the indicated resultant. The program also counts all roots in $(0,1)$ to certify coverage.

| Resultant | Isolating intervals (left numerators) |
|---|---|
| $\operatorname{Res}_v(P,P_v)$ | 4329, 578151, 588367, 645145, 653207, 685296, 880240, 917093 |
| $\operatorname{Res}_v(P,TP)$ | 4329, 33941, 515177, 585253, 605333, 645145, 653207, 685296, 895379, 917093, 998585 |

On each entire isolating interval the program verifies directly that the corresponding degeneracy of the original equations is absent. For $D=\partial_v$ or $T$, use the three-column Jacobian with columns $D(A,U,Z)$, $\partial_a(A,U,Z)$, $\partial_z(A,U,Z)$, taking $D$ at fixed $a,z$. Its determinant equals $A_a U_z$ times the derivative $DB$ after imposing the two endpoint equations. This identity follows by subtracting multiples of the last two columns from the first to set its first two entries to zero.

Start with $0\le v\le1$, $0\le a,z\le1/2$. A box is discarded when a physical inequality is impossible or when one of $A,U,Z$ or the appropriate determinant is bounded away from zero. Otherwise bisect a widest side of $(v,a,z)$ and test both halves. The checker rounds all interval endpoints outwards using integers in units of $2^{-64}$. It exhausts every box on all 19 slabs. Thus every physical root is regular and no physical branch has a stationary $q$. This treatment allows extraneous or repeated roots of the eliminant.

## 3. Global conclusion

For fixed interior $\alpha$, there are finitely many transition points. Indeed the physical balance is continuous, its endpoint signs are strict, and each zero is regular and isolated. The low-interval onset has a strictly positive balance, so it cannot be an accumulation point of zeros. These strict endpoint conditions persist locally in $\alpha$. Equivalently, any sequence of physical transitions with $\alpha\to\alpha_0\in(0,1)$ has a subsequence converging to a physical transition there, by compactness in $q\in[0,1]$ and continuity of the boundary balance. Around each zero the implicit function theorem gives one analytic branch. Compactness excludes any further roots near $\alpha_0$. Hence the number of transitions is locally constant and therefore constant on $(0,1)$. The exact single-root certificate at $\alpha=1/3$ fixes this number at one everywhere.

As $\alpha\downarrow0$, $0<v\le\sqrt\alpha$ and a nonempty low interval requires $q>(1-v)/(1+v)$. This forces $q\to1$. As $\alpha\uparrow1$, $d=(\alpha+v)/(1+v)\to1$, so $z<1-d\to0$. In the caller balance
```math
\alpha z[1+w(1-z)]=a[1-w(1-a)],\qquad w=q(1-2d),
```
eventually $w<0$, whence $a\to0$. The lower endpoint equation reads $q(1-a)(1-2a)=(1-v)/(1+v)$. Since $v=qd$, every limit point $q_*$ now satisfies $q_*=(1-q_*)/(1+q_*)$. Its unique positive solution is $\sqrt2-1$. The derivative of $q$ along the analytic branch has no zero by §2, so these endpoint limits give a strictly negative derivative throughout, also in $b$ since $d\alpha/db>0$. The source's balance sign criterion and the strict signs at $q=0,1$ give the two action ranges in the statement.

## Reproduction

Run the old eliminant reconstruction, then the all-bet checker. The new computation uses the `gp` executable from PARI/GP and the repository's pinned SymPy dependency.

```bash
python3 research/dependent-hands/verify_fgm_b1_b2.py
python3 research/dependent-hands/verify_fgm_all_bets.py
```
