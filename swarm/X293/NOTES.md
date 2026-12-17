STATUS 05:45 | now: applying angular rank, zero-d projection | since last: H1 both built, endpoint rank and all 101 pressure terms pass | next: specialize the filtered y-axis
ORCH please give X304 the revised final AlgLargeTiltZero at this pin. Off-section factors must carry c or ℓ explicitly in the normal ideal, as checked by normal.py. See interfaces.md at 05:45. No other change to inputs.
X304 and X305 inputs are in interfaces.md with latest zero precision at eeaeee9. X292 modules from ORCH are available. The shared spectral argument takes maximal log degree divided by weight to get a nonconstant Euler arc even in dimension greater than two. X292's log vanishing theorem does not apply directly since the b,s tangent directions can move without moving any available multiplicative coordinates.
For d≠0 the H2 fixed point y=−12/d gives a shortcut through the two free modes A=[t²]v, B=[t³]s, and C=[t⁶](u−v), W=[t⁶]w (signed, normal variables). See edge.py and edge_tail.py. The only possible arc is pure B with W=−32 B². On this arc ℓ and c have zero linear part since W is generically nonzero. The variational equations have full normal rank by waxis.py and rank.py. For d=0 use X153 L's quadratic comparison, then kill the unrestricted quadratic terms by projecting onto weight nine. See normal.py. Deadline 09:52 EST.

Endpoint linear algebra shortcut. See `swarm/sw run X293 swarm/X293/linear.py`.
Use t=(j*b-1)/2, A=a+1, r=1+dy/12, Z=A−r, H=4A−3r, S=1−j*s−t,
P=u+j*v, M=u−j*v, W=w+32t², Y=−12/d. In the first neighbourhood
of the angular arc the operator E=2δ has E(t)=−3t−S, E(P)=(4t−2)P,
E(M)=(−4t−6)M. On the pressure row, successively apply
(E+6), E, (E−3), (E−1). The coefficients of W, S, Z, H vanish
in that order. The surviving P,M polynomials have leading terms
±65536 t⁷. One more E gives leading terms +262144 t⁸ on both.
Thus P=M=0 generically and the previous rows force H,Z,S,W=0.
For c and ℓ use ℓ w²=e y³ PM and (√e y c)²=(ℓ w)² in the domain.
All normal directions vanish after saturation, contradicting Nakayama.
This replaces the determinant evaluations and works for all profiles.
