# Finite component pole after the forced norm

Shortcut to the H2 comparison in X153 G. Put Y=k², G=H−Y/4,
c=1/X and suppose the tilt has a pole over generic k with p finite.
Then T is finite as well. Put A=(alg k)[c,p,T], a subring of the
Laurent field, bounded at the place, with cA proper. All k-dependent
nonzero algebraic elements are units. Work modulo cA. In particular
the images of k and of G remain units.

First d=3. Otherwise c²D preserves A and cA by (2) and Riccati.
On the quotient it annihilates alg k. On z=p+jT, j²=−1, it acts by
multiplication by the unit j(d−3)Y²/(4nG). Also z is a unit. In this
case X and p are dependent, so z is algebraic over (alg k)(c).
Clearing denominators and removing common powers of c gives a nonzero
polynomial over alg k vanishing on z in the quotient. Choose one of
minimal degree. Differentiating gives another in smaller degree, a
contradiction in characteristic zero. No extension of a derivation
to a valuation ring is needed.

Now δ=cD preserves A and cA. Work in the quotient R=A/cA with its
induced derivation. Write Pᵢ=cⁱDⁱp, Tᵢ=cⁱDⁱT, uᵢ=(Pᵢ,Tᵢ). Then
δY=−2Y, δuᵢ=uᵢ₊₁−i uᵢ. Define
U=u₀·u₁=Y/4, J=det(u₀,u₁), S=u₁·u₁. The reduced angular and M rows
at weights three and four in X respectively give

    (δ+2)(2δ+7)J = 0,
    (δ+3)(2δ+7)S = 0.

Indeed the angular row is −60(J+det(u₀,u₂))−24(det(u₀,u₃)+det(u₁,u₂)).
The M row multiplied by Y is
−180U−144S−180u₀·u₂+72u₁·u₂+48u₂·u₂+48u₁·u₃.
Use u₀·u₂=−U−S and u₁·u₂=(δ+2)S/2.

Separate the eigenvalues of −2δ in SG=U²+J². On the left they are
6,7,10,11 and on the right 8,11,14. The 6 and 7 components force S=0
since H is a unit. Hence J²=−Y²/16, and δJ=−2J by differentiation.
Thus (2) at this boundary makes the slope
L=4(I²−H)p+12 b₁₁ T+6nY b₁₁ equal to 4nJ/Y, and δL=0.
Passing to the valuation gives L≈j n for one sign. Substituting
δp=(Yp/4−JT)/G and δT=(YT/4+Jp)/G in δL=0 gives

    4(I²−H)+12j b₁₁ ≈ 48 n b₁₁(p+jT).

If b₁₁=0 this forces I²=H, contradicting L≈jn. Otherwise p+jT is
near a fixed value. This is the exact input of ParticularAlgMatching.
