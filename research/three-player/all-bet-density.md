# Existence of the equal-caller density for every bet

**Research draft, 9 December 2026.** For every positive real bet $b$, the deck sizes admitting the equal-caller-threshold equilibrium of Kulhia and Kuikanmäki's Theorem 78 have a natural density. This includes all rational dependences among the three continuous thresholds. The answer is a finite union measure on their phase orbit closure. For independent thresholds it reduces to the determinant formula in the [earlier density theorem](three_player_density.md). [Source, Theorem 78 and Corollary 79](https://zenodo.org/records/24840890)

Let $v=(A,B,C)$ be the physical continuous thresholds and $H$ the closure of the negative multiples of $v$ modulo $\mathbb Z^3$. Equivalently, $H$ consists of the phases $x$ with $h\cdot x=0\pmod1$ for every integer vector $h$ satisfying $h\cdot v\in\mathbb Z$. The phases $-nv$ are equidistributed for normalized Haar measure on $H$. Indeed each character either equals 1 on this orbit or has a geometric sum of bounded size. The identity component of $H$ is a rational subtorus and its index in $H$ is finite, by the integer normal form for the annihilating character lattice.

For bounded deviations $z=(a,e,c)$ put $(\alpha,\beta,\gamma)=nv+z$. In a fundamental unit cube each integer triple of cut points corresponds to one lift $z=x+j$ of $x=\{-nv\}$, with $j\in\mathbb Z^3$. Only finitely many lifts need be retained. In fact all large-deck solutions lie in a fixed neighborhood of the closure of the bounded parallelepiped $R$ by the inverse-Jacobian argument in the earlier proof. Retain every cube translate meeting the closed unit neighborhood of $\overline R$. The ordering of all cut points holds automatically for these bounded lifts on sufficiently large decks.

For such a lift put
```math
\begin{aligned}
P(t)&=(b+3)(\gamma-1)(\gamma-2)-b(n-1)(n-2)-3t(t-1),\\
Q(t)&=(t-1)(3t-2\gamma)-(n-1)(n-2),\\
G&=\alpha((b+3)(\gamma-2)-b(n-\gamma))-b(n-2)(n-\beta).
\end{aligned}
```
Use these six polynomials in their order
```math
P(\alpha-1),\quad -P(\alpha),\quad -Q(\beta-1),\quad Q(\beta),\quad
G+(2b+3)\alpha,\quad -G.
```
The exact finite criterion is nonnegativity of all six once $n$ is large. The remaining upper bound on $G$ is redundant there since $((2b+3)C-b)n+O(1)>0$. On substituting $nv+z$ the coefficient of $n^2$ in each polynomial vanishes by the continuous equations. Write each remaining expression as $n f_i(z)+g_i(z)$, with affine $f_i$ and quadratic or lower $g_i$.

**Formula.** Let $S\subset H$ consist of phases for which at least one retained lift passes all six tests
```math
f_i(z)>0\quad\text{or}\quad (f_i(z)=0\text{ and }g_i(z)\ge0).
```
The density is $\mu_H(S)$. The union over lifts is taken before measuring. For a finite $H$, this is a count of orbit points divided by $|H|$, and membership itself is eventually periodic. For a positive-dimensional $H$, the formula integrates polynomial sign conditions over finitely many compact pieces of affine spaces. One can choose any fixed half-open fundamental cube convention.

**Proof.** Slice each component of $H$ by the coordinate cuts of the cube. In these coordinates there are finitely many affine pieces: the subgroup equations have integer normals, and their integer offsets range over a bounded set on the cube. Discard boundaries of positive codimension *in the component*. If an entire component lies in a coordinate cut, use its fixed half-open representative and retain it. On each remaining piece restrict every $f_i$ and $g_i$ for each candidate lift. A polynomial which is not identically zero on the affine span has a zero set of relative measure zero. Remove arbitrarily small relative neighborhoods of those zero sets and of the discarded edges, with boundaries of Haar measure zero. On the remaining compact pieces all nonidentically-zero $f_i$ are bounded away from zero. The exact sign of $nf_i+g_i$ there thus agrees uniformly with the sign of $f_i$ for all sufficiently large $n$. Where $f_i$ vanishes identically, the finite condition is exactly $g_i\ge0$, including the case of an identically zero $g_i$. For isolated components the same comparison holds directly at each point.

The finite-deck and limiting indicators consequently agree except on sets of arbitrarily small upper visiting frequency, by equidistribution. The indicator of $S$ is also Riemann integrable on $H$ by the same polynomial zero-set argument. This proves the formula. When $H$ is the full torus, faces have zero ambient measure, so this specializes to $\mathrm{vol}(R)$ using injectivity modulo the lattice. On a smaller component a face can carry positive measure, which is why its constant term enters the formula.

**Which parameters can be exceptional?** Every exceptional bet is algebraic. For fixed nonzero rational $r=(r_0,r_1,r_2,r_3)$, project the physical threshold equations, their strict ordering, and $r_0+r_1A+r_2B+r_3C=0$ onto the $b$-axis. Real quantifier elimination gives a semialgebraic subset defined over the rationals. The analytic nonidentity proved in the [generic theorem](three_player_density.md#4-generic-positive-bets) makes this subset discrete, hence finite, with real algebraic elements. Enumerating $r$ therefore enumerates all exceptional bets, with repetitions. For a specified real algebraic bet, all three physical coordinates are real algebraic and their rational relations with 1 are computable by linear algebra in their joint number field. In particular the unrestricted real-parameter density formula agrees with the determinant answer at every positive transcendental bet. The exceptional bets are also dense in $(0,\infty)$. Indeed $C(b)$ is analytic, strictly below 1 at finite $b$, and $C(b)^2\ge b/(b+3)$ by the first threshold equation. Thus it is nonconstant and its image on every open bet interval contains a nontrivial interval and hence a rational number. A rational $C$ gives a dependence. A simpler catalogue of dependent algebraic inputs and the effect of arbitrary pure strategies remain separate questions.

## An exceptional bet whose density differs from the ambient volume

Set $C=1/2$, $B=(1+\sqrt{13})/6$, and take the unique positive root $b$ of

```math
4(5-\sqrt{13})^2 b^2+81b-81=0.
```

Then $A=b(5-\sqrt{13})/9$, $L=3/2$, and direct substitution gives the physical solution $0<A<C<B<1$. The discriminant up to a rational square is $689-160\sqrt{13}$. Its norm is $141921$, strictly between $376^2$ and $377^2$. Thus the discriminant is not a square in $\mathbb Q(\sqrt{13})$ and $A$ does not belong to that field. Hence $1,A,B$ are rationally independent. Even and odd deck sizes are separately equidistributed in the horizontal two-tori at heights 0 and $1/2$.

At a fixed deviation $c\in\tfrac12\mathbb Z$, the first two pairs of face inequalities in the [earlier proof](three_player_density.md#1-bounded-deviations-and-the-limiting-parallelepiped) take the form $a=a_0+u$, $e=e_0+v$ with $0<u,v<1$ and
```math
a_0=\frac{2(b+3)Cc+3A-3(b+3)C+3b}{6A},\qquad
e_0=\frac{2Bc+3B-2C-3}{6B-2C}.
```
Put $w=(2b+3)A$ and $t=-La_0-be_0-A((2b+3)c-2b-6)-2b(1-B)$. The final pair keeps $t-w<Lu+bv<t$. Every face cuts each horizontal slice in a set of area zero, and the limiting open parallelepiped projects injectively. The area in the unit square below level $t$ is
```math
F(t)=\frac{t_+^2-(t-L)_+^2-(t-b)_+^2+(t-L-b)_+^2}{2Lb}.
```
Indeed the unrestricted first-quadrant triangle has area $t_+^2/(2Lb)$, and subtracting the two strips beyond the square and adding their overlap gives the formula. The function $t(c)$ strictly decreases with $c$, since $a_0,e_0$ have positive $c$-slopes. At $c=0$ its lower endpoint $t-w$ exceeds $L+b$, and at $c=1$ its upper endpoint is negative. Hence the sole contributing slice is $c=1/2$. The exact density is $(F(t)-F(t-w))/2$ at this height. Rational outward-rounded enclosures give
```math
0.20449884<d_b<0.20449886,\qquad
0.08651686<\mathrm{vol}(R)<0.08651688 .
```
Thus the generic determinant formula genuinely fails at this parameter. [Exact slice and interval checks](check_exceptional_density.py)

## An effective counting error at the four certified algebraic bets

More generally, suppose $b$ is real algebraic, $1,A,B,C$ are rationally independent, and the field generated by $A,B,C$ has degree $d$. For the equal-caller family the normalized count up to $N$ differs from $d_b$ by
```math
O_b\!\left(N^{-1/(4d)}(1+\log N)^{3/4}\right).
```
At $b=1,2,3,4$ one may take $d=8$ by the earlier field certificates, giving the exponent $1/32$.

For $0<\lVert h\rVert_\infty\le H$ choose the nearest integer $k$ to $h\cdot v$. Multiply $h\cdot v-k$ by a fixed positive integer clearing the algebraic denominators. Its field norm is a nonzero integer and its other $d-1$ conjugates are bounded by a constant times $H$ each. Thus $\lVert h\cdot v\rVert_{\mathbb R/\mathbb Z}\gg_b H^{-(d-1)}$. Geometric summation and the Erdős–Turán–Koksma inequality bound the discrepancy on axis-aligned boxes by $O_b(H^{-1}+N^{-1}H^{d-1}(1+\log H)^3)$. The logarithms come from summing $\prod_i\max(1,|h_i|)^{-1}$. Take $H=\lfloor N^{1/d}\rfloor$ and call this discrepancy bound $D$. [Niederreiter, exponential-sum discrepancy inequality](https://www.impan.pl/shop/en/publication/transaction/download/product/82627#page=22)

Discard the first $\lfloor\sqrt N\rfloor$ decks. For later decks the exact inequalities agree with the polytope tests off slabs of width $O_b(N^{-1/2})$ around their finitely many nonconstant faces, since the constant-order polynomials are bounded on the retained lifts. Partition the unit cube into $M^3$ smaller cubes. The inner and outer unions of cubes for the projected polytope, allowing for those slabs, differ in volume by $O_b(M^{-1}+N^{-1/2})$ because the boundary consists of finitely many planar pieces. Their counts differ from their volumes by at most $O(M^3D)$. Choosing $M$ of order $D^{-1/4}$ proves the estimate.

The constants can be computed for a specified algebraic input. Bound conjugates and clear denominators in the number field, and bound the six correction polynomials on a rational box containing the lifts. A starting deck and such a box for every true profile can also be found by testing successively larger bounds with real algebraic quantifier elimination on the exact inequalities. That search terminates: allowing real $n$ and real cut points subject to the same order and polynomial inequalities still gives the continuous threshold equations in the limit, and the same inverse-Jacobian proof bounds their deviations. After this starting deck the remaining polytope area and slab constants use only the given algebraic faces.

## Unequal calling cut points

Consider the source's ordered two-tail opening plan with $1\le\alpha<\gamma_2<\gamma_3<\beta\le n-1$ and a different upper calling threshold for each responder. Such a profile requires a **rational** bet. At any bet with independent $1,A,B,C$, the deck sizes admitting one have density zero. In particular, adding this entire ordered asymmetric family to the equal-threshold family leaves the previously computed density unchanged at bets 1–4. Arbitrary pure strategies and orderings are a broader question.

Indeed source Theorem 78 gives $\gamma_3=\gamma_2+1$ and $G=0$ at $\gamma=\gamma_3$. Expanding the latter equality gives
```math
b\big((n-2)(n-\beta)-\alpha(2\gamma-n-2)\big)=3\alpha(\gamma-2).
```
The right side is a strictly positive integer. The factor multiplying $b$ is an integer, proving rationality.

For the density assertion, replace the lower caller's threshold by the higher one. This changes the opener's return conditional on his card on at most $n-2$ ordered deals, with a bounded change per deal for the fixed bet. At each of the four adjacent opening-boundary cards the equal-threshold gain therefore satisfies the required signed inequality to within $O_b(n)$. Its differences across each adjacent pair are already $O_b(n)$ by Theorem 78. It follows that $P(\alpha),Q(\beta)=O_b(n)$ while $G=0$. The compactness and inverse-Jacobian argument of the earlier density theorem applies to these three residuals unchanged: every such profile has bounded deviations from $nv$. The character argument in full dimension now places all large-deck phases within any prescribed neighborhood of the finitely many translated planes $f_6(z)=0$, because $0=G=n(-f_6(z))-g_6(z)$. This affine form is nonconstant (its $a$ coefficient up to sign is $L>0$). Such neighborhoods have vanishing Haar measure as their width tends to zero. Equidistribution proves upper density zero. [Source, Theorem 78 and its final unequal-threshold condition](https://zenodo.org/records/24840890)

## Three-player Kuhn with an all-check path

For the different three-player **Kuhn** game with $n\ge4$ distinct ranks, pot $P$ and single bet $w>0$, there exists a pure Nash equilibrium in which everyone always checks on the equilibrium path exactly when $P(n-3)\le2w$. Billingham derives this threshold in unit-bet normalization from the profitability of a bottom-card bluff. [Billingham, §2](https://arxiv.org/abs/1802.04670)

To see sufficiency, let all players check and let only the highest rank call a bet. An opener below the highest faces it with probability $2/(n-1)$ and then loses $w$ relative to checking. In its absence, the bettor gains at most the pot. The highest rank already wins and receives no calls. For necessity, any player holding the highest rank on an all-check path must receive zero probability of a call after deviating to bet, or would profit. At each successive response with no prior call this forces every non-highest rank to fold: any such rank can be dealt to that responder when the deviating bettor holds the top rank. Therefore a bottom-card bet wins the whole pot whenever neither opponent holds top and loses at most $w$ otherwise. Its profitability above the threshold precludes an all-check path. This branch leaves open the general higher-pot equilibrium catalogue and deterministic-play losses.
