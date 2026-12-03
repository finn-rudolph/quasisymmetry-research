# A Hessian obstruction for the tilted translational Jordan branch

**Written characteristic-zero proof with an exact finite calculation, internally
checked.** A non-Killing analytic or formal angular mode whose angular
derivative is a pure axial translation at a tilted elliptic magnetic axis
requires its three normalized Hessian parameters to lie in an algebraic set
of dimension at most one. Equivalently, the Hessian obstruction has
codimension at least two, even with every higher flux jet, profile jet
and mode coefficient free. There is also a nontrivial necessary condition on the
three lower profile/mode coefficients for *each* tilted elliptic Hessian.
An exact six-variable elimination at all Hessians remains open.

## Equations and normalized lower data

Use length-normalized R=1+x, y=z, and W=∫dψ/I as in `../inverse/axis.md`.
Write Hess W=(a,b;b,d), with d≠0 and b≠0. Set w=W/d,
ell=a/d, τ=b/d, t=τ² and g=d². The quadratic homogeneous part
is w₂=(ell x²+2τxy+y²)/2. The physical guard is ell>t>0 and g>0.
Absorb constant powers of d in the two normalized free GS profiles S,V:

    Δw−w_x/R+S(w)(1+g|∇w|²)+V(w)(R²−1−g|∇w|²)=0.
    
Indeed the original profile functions are evaluated at dw and divided by d.
Therefore S₀=−ell−1 and V₀≠0 is the pressure guard.

Use the representative with ∂φv=β e_z, β≠0, and write
v=A e_R+Rd e e_φ+(Z+βφ)e_z. The equations below imply
A has order at least two and Z_y(0)=0. Write H=Z_x(0), so the
zeroth-order twist closure imposes β=bH. The assumed β≠0 thus
permits the normalization H=1, β=b. Remove constant axial rotation
and translation, giving e(0)=Z(0)=0. Write q=w_x, r=w_y and

    N=r² A_x−qr(A_y+Z_x)+q² Z_y,
    T=q(A_y+Z_x)−2r A_x,      U=−r(A_y+Z_x)+2q Z_y.

The strain and divergence equations in `../inverse/axis.md` reduce exactly to

    A=R g N,     Z_y=−A_x−A/R,
    e_x=T/R,     e_y=U/R−τ/R².                                      (1)

Constant twist closure for general H follows by evaluating
∂y(T/R)−∂x(U/R−(β/d)/R²)=0, yielding 2τH−2β/d.
The first two equations of (1) require A₁=0, Z₁=x after normalization.

## Triangular compatibility in every degree

For m≥3, A_(m−1) is obtained from lower data in the first equation. Divergence
determines Z_(m−1) up to h x^(m−1). In degree m−2 of the twist closure,
w_m contributes 2∂xy w_m and the new h contributes

    (m−1)[mτ x^(m−2)+(m−2)x^(m−3)y]h.

Mixed integration fixes every mixed monomial of w_m up to the h-column

    H_m=−mτ x^(m−1)y/2−(m−1)x^(m−2)y²/4.

In degree m−2 of GS the new profile coefficient multiplies P_m=w₂^k for
even m=2k+2, and P_m=2xw₂^k for odd m=2k+3. These two shapes follow
from the degree-zero term of 1+g|∇w|² and degree-one term of R²−1−g|∇w|².
The fresh h multiplies ΔH_m. Two pure monomials x^m,y^m in w_m fix the
GS endpoint coefficients. Label the remaining coefficient rows by the
power j of y (1≤j≤m−3).

- m=3 has two free scalars h₂,V₀.
- At m=4 choose S₁ freely. In row 1 the coefficient of h is −12τ.
- At m=5 the determinant of (ΔH_m,P_m) in rows 1,2 is −18τ.
- For m≥6 row m−3 has zero h-column. Its profile coefficient is a
  nonzero rational multiple of τ for even m and nonzero rational for odd
  m. Row 2 then determines h by the nonzero rational coefficient
  −(m−1)(m−2)(m−3)/4. Every other interior row must vanish.

Thus h₂,V₀,S₁ are the only additional scalar parameters at any degree.
At m=6,7,8,9 the counts of necessary equations are 1,2,3,4. Reflection
τ→−τ, y→−y, A→−A(x,−y), Z→Z(x,−y) makes a row j transform by
(−1)^j. The denominators are solely rational units times powers of τ.
After removing a common power of τ every residual belongs to
Q[ell,h₂,V₀,S₁,t,g]. The calculation verifies this parity directly in
every monomial as well. Removing those factors preserves the zero set
on t≠0.

The flux recurrence and the ten polynomials are generated in
`tilted_jordan.py`. At (ell,h₂,V₀,S₁,τ,g)=(3,2,−1,1,1,4) it independently
reconstructs e, recomputes all four uneliminated strain equations and
recomputes every GS residual in ordinary rational arithmetic. At any tilted
elliptic Hessian, the first residual F₆ already restricts (h₂,V₀,S₁).
Indeed it is linear in S₁ and the coefficient of h₂ V₀² S₁⁰ is −4g/3.
The exact derivative divided by 2! is given in `jordan_initial.txt`.

## Proof of the Hessian-only obstruction

Give (h₂,V₀,S₁) weights (1,1,2). The ten normalized equations have weighted
degrees (3,4,4,5,5,5,6,6,6,6) over Q[ell,t,g]. Construct a matrix whose
rows are the coefficient vectors of every monomial multiple of every
equation of weighted degree at most seven. Form its column index as the
union of the actual supports over Q[ell,t,g], before specializing any
parameter. This yields 81 rows and 69 columns including the constant
monomial. At (ell,t,g)=(3,1,4) the matrix has rank 69 modulo 40009, as
`jordan_generic.py` and `jordan_generic.txt` verify. All coefficient
denominators at these degrees are coprime to this prime, as the successful
coefficient reductions check. Consequently some 69-square minor D is a
nonzero rational polynomial in the three Hessian parameters. Where D≠0,
the 69 columns have full rank, so the row span includes the coefficient
vector of the constant polynomial 1. A row is a multiple of a necessary
equation. No simultaneous zero over the algebraic closure can therefore
exist. Equivalently, every candidate Hessian lies in the rank-deficient
locus, the common zero set of the 69-square minors. This algebraic set is
proper even within the tilted elliptic real region, as (3,1,4) lies in that
region and has maximal rank. It contains all potentially exceptional
lower data, including those with V₀=0.

The special fibre (3,1,4) also has an independent exact rational unit
Gröbner basis after saturation by V₀, recorded in `jordan_slice.txt`.
A single empty affine fibre alone would fail to establish generic emptiness
because of escape to infinity. In this computation the weighted-projective
closure of the specified generators really does retain the infinity point
[h₂:V₀:sqrt(S₁)]=[0:1:0]. See `jordan_projective.txt`. The matrix proof
uses the exact sparse support to avoid that difficulty.

Reproduce the characteristic-zero proofs from the repository root:

~~~sh
swarm/sw run X79 swarm/X79/round/jordan_generic.py
swarm/sw run X79 swarm/X79/round/jordan_initial.py
swarm/sw run X79 swarm/X79/round/jordan_slice.py
~~~

The cluster requests JTR1 and JTR2 cover the remaining candidate Hessians
by retaining all six scalar parameters and the physical nonvanishing guard.

## A complete one-parameter physical Hessian family

At ell=3 and t=1, **all nonzero complex g** are excluded for all choices of
h₂,V₀,S₁, including zero pressure slope. This ranges over both tilt signs
and arbitrary physical strength |d|>0. The computation uses the same
81-by-69 matrix as above. See `line_pencil.py g --exact-tail` and the
exact results in `line_g.txt`.

Regard the entries as polynomials in g. The maximal matching sum of the
entry degrees over all 69-square minors is 167. The Leibniz formula
therefore gives 167 as a uniform determinant degree bound. The first
minor uses a row matching attaining this bound. For the other three
minors choose independent rows after three deterministic row permutations
at g=4. Compute all four determinants modulo 40009 at 168 consecutive
values of g and interpolate. Their degrees are 167,144,151,147 and their
g-orders are 49,51,50,52. Their modular gcd is precisely g^49.

The degree-167 minor has a matching lower bound of 48 for its g-order.
For its square cost matrix of entry orders, dual matching weights a_i,b_j
with a_i+b_j≤ord A_ij, equal on the matching, give Σa_i+Σb_j=48.
Thus C_ij=g^(−a_i−b_j) A_ij are polynomials and det(A)=g^48 det(C).
The exact rational rank of C(0) is 68. This proves g^49 divides det(A)
over Q. The first nonzero coefficient of its modular reduction is therefore
the constant of det(A)/g^49, which is a unit modulo the prime.

Here is the characteristic-zero lifting argument for both boundaries.
Use integer primitive divisors after clearing coefficient denominators
that are units at 40009. Since the leading coefficient of det(A) is
nonzero modulo the prime, every primitive divisor of det(A) preserves
its degree on reduction. If an irreducible divisor other than g divides
all the minors, it must also divide det(A)/g^49. Its reduction divides
the modular gcd g^49 and also a polynomial with nonzero constant.
It must be constant, contradicting preserved degree. Thus the four
minors have no common nonzero root over the algebraic closure of Q.
Over this family the row span contains the constant polynomial for every
nonzero strength.

The factor g^49 above holds for the **same minor over the entire Hessian
polynomial ring**. For the limit matrix C(0) before specializing (ell,t),
permute its matched columns, making the matching diagonal. The strong
components of its tight-edge directed graph give diagonal blocks after
a common topological ordering of rows and columns. One block has size 66.
Matching upper bounds on its entry degrees give bidegree at most (24,74)
in ell,t for that block determinant. It vanishes in exact rational
arithmetic at every point of the 25-by-75 grid of consecutive integers
starting at zero. Tensor-product polynomial interpolation proves that
the block determinant vanishes identically. Therefore C(0) is singular
over Q(ell,t), so g^49 divides this minor in Q[ell,t,g]. The grid
calculation is reproduced by `line_pencil.py g --symbolic-tail`;
see `line_g_symbolic.txt`.

Consequently any common irreducible Hessian divisor of the maximal
minors other than g must be independent of g. Indeed the matching
upper degree 167 and lower divisibility 49 hold over Q[ell,t,g].
If a common primitive divisor D≠g has positive g-degree, specialize
at (3,1) and reduce at 40009. Preserved upper degree for the first
minor preserves deg_g D. But D divides the low minor after removal of
g^49. Its reduction therefore has to be a common divisor of the
modular gcd g^49 and a polynomial with nonzero constant. This contradicts
the positive g-degree. Here primitivity can be taken in Z localized at
the prime, since at least one coefficient of the high minor is a p-unit.

It follows that for a nonempty Zariski-open set of shapes (ell,t), **each
nonzero strength g** is excluded, uniformly in higher Cauchy and profile
data. In fact every codimension-one component of the maximal-minor
locus other than g=0 is a cylinder over a shape curve. All its remaining
components have dimension at most one and their projection is contained
in finitely many curves or points of the shape plane. The next step excludes the remaining divisorial components.

## Codimension at least two for the tilted Hessian

Write D(ell,t,g) for the particular maximal minor with matched order 48
and uniform actual order at least 49 from the preceding section. Let
C(ell,t)=[g^49]D. Multiplying D by a fixed nonzero integer to clear row
denominators has no effect here. Those integer factors are all units modulo
40009. We know C(3,1) is a unit modulo the prime.

We certify C has bidegree (9,59) and total degree 62. In the dual-scaled
matrix A(g) with D=g^48 det(A), write A₀=A(0), A₁=A′(0). Then C is the
linear coefficient of det(A₀+gA₁). For each allowed position of the single
A₁ entry in a term of that coefficient, bound the remaining degree in ell
by a maximum-weight matching on the complementary minor of A₀. Doing the
same for t bounds the bidegree by (27,79). The computation reconstructs
the degree from the entire integer grid 0≤ell≤27, 0≤t≤79. At each grid
point where A₀ has rank below 68 the derivative vanishes. At rank 68,
let u generate the right nullspace and choose any u_j≠0. The derivative
equals det(A₀ with its j-th column replaced by A₁u)/u_j. Indeed the
adjugate equals u times a row, and Jacobi's determinant formula gives
the claim. Both nullspace and determinants use exact integer arithmetic
after the constant row clearings. The two sets of finite differences
on the grid give the tensor-product binomial-basis coefficients of C.
Distinct degree-maximum basis monomials have distinct highest monomials
in the ordinary basis. The reported bidegree and total degree therefore
have their ordinary polynomial meanings. On (ell,t)=(3+2x,1+3x) the
modular univariate degree of C is also 62. The check at x=0 compares C
to the coefficient of the independently interpolated original determinant,
including its row-clearing units. See `endpoint_shape.py` and
`shape_exact.txt`.

Now suppose that a nonconstant irreducible polynomial P divides all
maximal minors, with P different from the guard g. The preceding section
proved P is independent of g. It consequently divides each g-coefficient
of D, in particular C. The preserved total degree of C on the modular
shape line implies preservation of the total degrees of its primitive
factors. Thus P(3+2x,1+3x) modulo 40009 has positive degree. Its constant
term is nonzero because C(3,1) is a unit there.

Substitute (ell,t,g)=(3+2x,1+3x,x) in four full maximal minors. Their
determinants are interpolated modulo 40009 from sufficiently many values,
using the Leibniz matching degree bound 532. Their gcd is x^49, shown
in `line_mixed_gcd.txt`. The positive-degree restricted P must divide
this gcd and has nonzero constant term, which is impossible. Thus the
only possible irreducible common Hessian divisor is g. The same holds
geometrically because a codimension-one component over the algebraic
closure would give a rational common divisor by taking conjugates.
It follows that on g≠0 the common maximal-minor locus in affine
three-space has dimension at most one. Its elliptic real locus obeys
the same bound. On b,d≠0 the substitution from the normalized physical
Hessian (a,b,d) to (ell,t,g)=(a/d,b²/d²,d²) is finite, so the same
dimension bound holds on the physical Hessians. The argument makes no
pressure guard or periodicity restriction on candidate modes.

Reproduce the three certificate parts from the repository root:

~~~sh
swarm/sw run X79 swarm/X79/round/line_pencil.py g --symbolic-tail
swarm/sw run X79 swarm/X79/round/line_pencil.py g --endpoint-shape --exact-grid
swarm/sw run X79 swarm/X79/round/line_pencil.py line --expect-gcd-power 49
~~~

A direct mixed-line degree test without the shape polynomial left a gap
of 53 against the total-degree matching bound. The shape-polynomial
calculation supplies the required degree preservation for every possible
common divisor. Curves or isolated points of the rank locus can still
survive. JTR1 and JTR2 test the full guarded ideal.
