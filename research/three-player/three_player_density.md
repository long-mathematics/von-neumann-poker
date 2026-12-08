# Exact densities of canonical three-player pure equilibria

Christopher D. Long — 5 December 2026.

This note proves a natural-density theorem for the equal-caller-threshold family in Jaakko Kulhia and Jari Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker* (2026), [Theorems 77–78 and Corollary 79](https://zenodo.org/records/24840890), addressing the density question in §23.5. The source supplies the continuous thresholds, the exact finite equilibrium inequalities, and convergence of the normalized finite thresholds. The density argument and rational-independence certificates are established below.

The model has three players, each anteing one, with three distinct cards dealt without replacement from the ranks $0,\ldots,n-1$. The first player checks or bets a fixed $b>0$; the other two players then each call or fold without seeing the other's decision. The family studied here uses one common calling threshold. Other pure strategy forms may enlarge the set of deck sizes admitting some pure equilibrium.

## Statement

Fix a bet $b>0$. Let $A,B,C$ be the physical continuous thresholds, uniquely characterized by

```math
0<A<C<B<1,\qquad
3A^2=(b+3)C^2-b,\quad
3B^2-2BC-1=0,\quad
A((2b+3)C-b)=b(1-B).
```

Let $D_b$ be the set of deck sizes $n$ admitting a pure equilibrium of the following form: Player 1 bets on cards below an integer threshold $\alpha$ and on cards at or above $\beta$, and both callers call on cards at or above the same integer threshold $\gamma$, with $1\le\alpha<\gamma<\beta\le n-1$. Put

```math
L=(2b+3)C-b,\qquad
K=(2b+3)A+\frac{L(b+3)C}{3A}+\frac{bB}{3B-C}.
```

**Theorem.** If $1,A,B,C$ are linearly independent over $\mathbb Q$, then $D_b$ has natural density

```math
\boxed{
d_b=\lim_{N\to\infty}\frac{\#(D_b\cap[1,N])}{N}
=\frac{(2b+3)A}{K}.
}
```

The independence hypothesis holds for $b=1,2,3,4$. It also holds for every positive real $b$ outside a countable exceptional set.

| Bet $b$ | Density, numerical illustration | Prime used for the exact irreducibility certificate |
|---:|---:|---:|
| 1 | 0.0824268667888629866 | 11 |
| 2 | 0.0451085084195397456 | 37 |
| 3 | 0.0258034439282460257 | 11 |
| 4 | 0.0157239807356394251 | 151 |

The displayed formula is exact. Its decimal evaluations are not inputs to the proof.

## 1. Bounded deviations and the limiting parallelepiped

For a finite threshold profile write

```math
\alpha=nA+a,\qquad \beta=nB+e,\qquad \gamma=nC+c.
```

Corollary 79(a) gives convergence of normalized thresholds along every sequence of such equilibria with $n$ tending to infinity. The exact inequalities of Theorem 78 imply that the three continuous threshold equations have residual $O(1/n)$ at $(\alpha/n,\beta/n,\gamma/n)$. Their Jacobian at $(A,B,C)$, using the first, second, and caller-balance equations, is

```math
J=\begin{pmatrix}
-6A&0&2(b+3)C\\[2pt]
0&6B-2C&-2B\\[2pt]
L&b&(2b+3)A
\end{pmatrix},\qquad
\det J=-6A(6B-2C)K\ne0.
```

All quantities in $K$ are positive: in particular $L=b(1-B)/A>0$. The local inverse theorem therefore improves the normalized convergence to $O(1/n)$. Consequently every sufficiently large finite equilibrium has $a,e,c$ bounded by a constant depending only on $b$. This step is needed before using the uniform expansions in Corollary 79.

Define the affine forms

```math
L_1=2(b+3)Cc-6Aa+3A-3(b+3)C+3b,
```

```math
L_2=(6B-2C)e-2Bc-3B+2C+3,
```

```math
L_3=La+A((2b+3)c-2b-6)+be+2b(1-B).
```

The open limiting parallelepiped $R$ consists of the deviations satisfying

```math
-6A<L_1<0,\qquad
0<L_2<6B-2C,\qquad
-(2b+3)A<L_3<0.
```

On the bounded deviation region, the exact finite inequalities differ from these inequalities by $O(1/n)$. Thus any fixed strictly shrunken $R$ gives actual equilibria for all sufficiently large $n$ whenever its phase contains an integer threshold triple. Conversely, every equilibrium phase lies in any fixed expansion of the closure of $R$ for all sufficiently large $n$. The threshold order constraints hold automatically in these bounded regions because $A<C<B$ are strictly separated.

The determinant gives

```math
\operatorname{vol}(R)
=\frac{6A(6B-2C)(2b+3)A}{|\det J|}
=\frac{(2b+3)A}{K}.
```

## 2. No overlap under integer translates

To count deck sizes by this volume, we must exclude multiple profiles at a single limiting phase. Solving the first two rows for $a,e$ shows that the total width of $R$ in the $c$ direction is

```math
\frac{(2b+3)A+L+b}{K}
=\frac{(2b+3)(A+C)}{K}<1.
```

Here is a uniform proof of the strict inequality for every $b>0$. The first threshold equation gives

```math
((b+3)C)^2-(b+3A)^2=3b(1-A)^2>0,
```

so $(b+3)C-3A>b$. Consequently,

```math
(b+3)L-3A(2b+3)
=(2b+3)((b+3)C-3A)-b(b+3)>b^2>0.
```

It follows that $L(b+3)C/(3A)>(2b+3)C$, proving the desired width bound.

If two points of $R$ differ by an integer vector, their $c$ coordinates must therefore coincide. The first inequality then gives $|\Delta a|<1$, and the second gives $|\Delta e|<1$. Both remaining integer differences vanish. Thus $R$ is injective modulo $\mathbb Z^3$, and its image in the torus has Haar measure $\operatorname{vol}(R)$. Its boundary has measure zero.

If $1,A,B,C$ are rationally independent, the phases $n(A,B,C)$ are equidistributed modulo $\mathbb Z^3$. This follows directly from the geometric-series estimate for every nonzero integer Fourier frequency and Weyl's criterion. An integer threshold triple has deviations in $R$ exactly when the negative phase $-n(A,B,C)$ lies in its torus image; these negative phases are equidistributed as well. Apply equidistribution to the shrunken and expanded regions from §1, then let the expansion size tend to zero. Their projected measures tend to $\operatorname{vol}(R)$, since the limiting boundary has measure zero. This proves the density formula.

## 3. Exact rational independence for four bets

Define the following polynomials in a variable $z$:

```math
\ell(z)=(2b+3)z-b,\qquad U(z)=(b+3)z^2-b,
```

```math
N(z)=2b^2(1-z)+U(z)\ell(z)^2,\qquad
D(z)=2b(3-z)\ell(z),
```

```math
P_b(z)=3N(z)^2-U(z)D(z)^2.
```

Eliminating $B$ from the continuous equations yields

```math
A=\frac{N(C)}{D(C)},\qquad
B=1-\frac{A\ell(C)}b,\qquad P_b(C)=0.
```

The denominator $D(C)$ is positive on the physical solution. For $b=1,2,3,4$, the primitive part of the degree-eight integer polynomial $P_b$ is irreducible over $\mathbb Q$. The exact modular certificates use the primes displayed above. For each indicated prime $p$, its reduction retains degree eight and satisfies

```math
z^{p^8}\equiv z\pmod{P_b},\qquad
\gcd(P_b,z^{p^4}-z)=1.
```

These are the degree-eight finite-field irreducibility conditions, since the only prime divisor of eight is two. The [certificate checker](verify_three_player_density.py) reconstructs the primitive polynomial and verifies both conditions with exact finite-field polynomial arithmetic.

Suppose a rational relation $r_0+r_1A+r_2B+r_3C=0$ existed. Multiplication by $D(C)$ would give

```math
(r_0+r_2+r_3C)D(C)
+\left(r_1-\frac{r_2\ell(C)}b\right)N(C)=0.
```

The left side is a rational polynomial in $C$ of degree at most five. Since $C$ has degree eight, this polynomial must vanish identically. Its degree-five coefficient first gives $r_2=0$; its degree-four coefficient then gives $r_1=0$; the remaining identity gives $r_0=r_3=0$. This proves independence.

## 4. Generic positive bets

The physical thresholds $A(b),B(b),C(b)$ are real analytic on $(0,\infty)$. This follows from the analytic implicit function theorem applied to the continuous equations: the physical solution is unique, and the Jacobian in §1 is nonsingular at every positive bet. The local analytic solutions therefore agree on overlaps and form the global physical branch.

For any nonzero rational vector $r$, the analytic function $r_0+r_1A(b)+r_2B(b)+r_3C(b)$ is not identically zero, because it is nonzero at $b=1$ by §3. Its zero set is discrete and hence countable. Taking the union over the countably many rational vectors shows that rational independence, and therefore the density formula, holds outside a countable exceptional set. This argument does not identify all members of that exceptional set and does not assert failure of density there.

## Reproduction and remaining questions

From the repository root:

```bash
python3 -m pip install -r requirements-theory.txt
python3 research/three-player/verify_three_player_density.py
```

The same check is included in `make check-theory`. It verifies the exact irreducibility certificates; the analytic argument above establishes the asymptotic density.

This resolves the natural-density question for the source's equal-caller-threshold family at the four displayed integer bets and generically in the bet parameter. An effective error term, a classification of exceptional bet parameters, and unrestricted pure-equilibrium existence remain separate questions. See the [current research questions](../../docs/open-problems.md) for their status.
