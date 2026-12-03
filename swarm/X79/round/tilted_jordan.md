# A Hessian obstruction for the tilted translational Jordan branch

**Written characteristic-zero proof with an exact finite calculation, internally
checked.** A non-Killing analytic or formal angular mode whose angular
derivative is a pure axial translation at a tilted elliptic magnetic axis
requires the vanishing of a nonzero polynomial in the three normalized
Hessian parameters. This holds with every higher flux jet, profile jet and
mode coefficient free. There is also a nontrivial necessary condition on the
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
