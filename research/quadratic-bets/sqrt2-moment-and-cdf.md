# A certified first moment and an all-overlap phase CDF at bet $\sqrt2$

**Research draft, 9 December 2026.** The [quadratic distribution theorem](quadratic_bet_distribution_theorem.md) represents the logarithmic law of $Y_n=W_1(n)/n^{2/3}$ by a compact phase average. Its first moment satisfies
```math
0.37463 < \int z\,d\overline\mu(z) \le
\frac{7658076632049457}{19660800000000000}<0.38951 .
```
The same open decimal interval encloses the limiting logarithmically weighted mean of the actual deck sequence, since $Y_n$ is uniformly bounded. The [standard-library checker](sqrt2_moment.py) uses integer and rational arithmetic.

## Lower bound

Write $q=\sqrt2$, $A=3-q$, $B=(2+3q)/7$, $C=(6+2q)/7$ and $F(x,y)=Ax^2+\max(By,-Cy)$. The local phase CDF is the area of the projection of $K_z=\{F\le z\}$ to a torus of area one. At every phase, this projected area is at most $\min(1,Kz^{3/2})$ with $K=4(B^{-1}+C^{-1})/(3\sqrt A)$. Integrating one minus this bound gives a lower bound on the mean,
```math
\int_0^{K^{-2/3}}(1-Kz^{3/2})\,dz
=\frac35 K^{-2/3}=0.3746393573\ldots.
```
The checker proves the strict decimal comparison by cubing both positive sides and bounding $\sqrt2$ between rationals.

## Upper bound over translations and phases

Let $p,t$ be independent uniform variables in $[-1/2,1/2]$. Let the phase be uniform in $\log r$ on $[\log(5/8),\log((5/8)(1+q))]$, one whole period. For a lattice translate indexed by $(i,j)\in\mathbb Z^2$, put $P=p+i$, $T=t+j$ and
```math
X=T/2+q(P+T)/4,\qquad Y=-P+(q-1)T .
```
The observed cost is the minimum over these translates of $A X^2/r^2+r\max(BY,-CY)$. This is the basis of the quadratic theorem and has absolute determinant one before diagonal scaling.

Divide both translation coordinates into 48 equal intervals and the log phase into 32 equal intervals. For any fixed translate, its cost is convex in each of $p,t,\log r$ separately. At fixed $p,t$ this follows from the nonnegative coefficients of $r^{-2}$ and $r$. At fixed $r$ it follows from the squared and piecewise linear terms. The cell average of this translate's cost is therefore at most the average of its eight vertex costs, by the trapezoid inequality applied successively in three variables. The cell average of the minimum is bounded above by the smallest such upper bound over any chosen list of translates. The checker uses the nine translates with $|i|,|j|\le1$.

For a vertex it encloses $(X,Y)$ using $1.414213562373<q<1.414213562374$, checked by squaring. It rounds $AX^2$ and $\max(BY,-CY)$ upwards to multiples of $10^{-6}$. The log-phase endpoints are $r_i=(5/8)(1+q)^{i/32}$. Integer bisection on the 32nd power encloses each $r_i$ in rational endpoints. On each phase interval it rounds the endpoint averages of $1/r^2$ and $r$ upwards to multiples of $10^{-6}$. Multiplication by the four torus-vertex coefficients and averaging the resulting exact upper sums gives the rational bound in the opening statement. No trajectory samples enter the calculation.

## Exact fixed-phase CDF beyond first overlap

For every real algebraic phase $r>0$ and level $z\ge0$, the local CDF can also be evaluated by a finite arrangement of lines and parabolas. The method counts overlaps of any multiplicity. It gives a symbolic algorithm for the entire CDF at each such phase.

Let $P_0$ be the closed centered fundamental parallelogram from $p,t\in[-1/2,1/2]$ under $(X/r,rY)$ above. Write $d=2q$ and $\alpha=q-1$. For a translate $K_z+v$ to meet $P_0$, its center must satisfy
```math
|v_x|\le H=\max_{w\in P_0}|w_x|+\sqrt{z/A},\qquad
|v_y|\le J=\max_{w\in P_0}|w_y|+z/\min(B,C).
```
The maxima are obtained at the four vertices. Inverting the lattice basis gives $j=rv_x+v_y/(dr)$ and $i=\alpha j-v_y/r$. Thus enumerate $|j|\le rH+J/(dr)$ and $|i|\le\alpha(rH+J/(dr))+J/r$. These are finite algebraic bounds. For each center the vertical slice of $K_z+v$ lies between the graphs
```math
v_y+\frac{A(x-v_x)^2-z}{C},\qquad
v_y+\frac{z-A(x-v_x)^2}{B},
```
and is empty where the lower graph exceeds the upper. Add the nonvertical supporting lines of $P_0$ to the list, merging identical polynomials. Split its horizontal projection at all vertex abscissas, at vertical edges, and at every real intersection abscissa of any two different graphs. All of these are algebraic numbers obtained by equations of degree at most two over the input field. On each open slab the vertical ordering is constant. Take a test point between each successive pair of graphs at an interior abscissa. Keep the band exactly if it lies inside $P_0$ and inside at least one translated body, as decided by the defining inequalities at the test point. Integrate upper minus lower polynomial over the slab for every kept band. Boundary edges and isolated crossings have zero area. The sum is the area of the union inside $P_0$, exactly the local CDF. In particular, its value is a real algebraic number for algebraic inputs. Integrating these phase CDFs over the full unit period is a further operation for the logarithmically averaged law.
