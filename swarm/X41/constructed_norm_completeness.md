Last updated 2026-11-22 23:38 by X41 (Codex), moving-family assistant

# Completeness mechanism for the constructed1,612 parameter pairs

Evidence: all exact norm identities, Newton faces, boundary jets and the
finite-O/count argument have passed independent replay and mathematical review
(`constructed_norm_audit.md`, `constructed_completeness_audit.md`). The complete
modular source828 certificate also passed a fresh independent replay: all41
reverse source identities, all820 S-pairs, native staircase count and direct
reduction of the exact primitive input. Thus the count below is independently
checked. It concerns the constructed family only, not all nonzero-offset
branches of the full normalized incidence.

Let P_0,...,P_9 in Z[r,z] be the explicit primitive norm equations of
`constructed_norm_equations.md`. Put p=65521, O=Z_(p), and

    B=O[r,z]/(P_0,...,P_9),    A=B tensor_O Q.

We prove that B is finite over O using exact Newton supports and modular face
gcds. We then account for every generic length using806 already constructed
points and22 boundary lengths. No guard is inverted in B, avoiding an
unjustified assumption about the integrality of guard inverses.

## 1. Generic finiteness, including the parameter boundary

On z*r*(r+6)*(r-2)!=0, the ten equations are exactly the shared-background
criterion. The constructed parameter set is already known finite by
`conditional_container.md` and the separate exceptional-line checks.

The exact axis restrictions of the primitive equations have gcds

    r=0:       (z+1)^2,
    z=0:       (r^2-4r+2)^3,
    r=-6:      1,
    r=2:       1,

up to nonzero rational constants. These follow directly from the exact
primitive face computations in `runs/constructed_norm_boundary.json.gz`:
the individual vanishing orders on each of these lines are zero, since the
maximal possible r,r+6,r-2 powers were removed separately from each P_j;
the recorded individual z orders are also zero. Reversing the torus monomial
coordinate when necessary gives the displayed gcds. Therefore the boundary
support consists of the rational point(0,-1) and the two conjugate points
(2+sqrt(2),0),(2-sqrt(2),0). All generic support is finite, so A is a finite
Q-algebra, possibly nonreduced.

## 2. Every generic coordinate is integral at p

`constructed_norm_boundary.py` reads the EXACT integer P_j, constructs their
exact union Newton polygon, and records all individual initial forms at every
facet normal. This does not infer a Newton support from a modular sample.
Every endpoint coefficient of every individual initial form is a p-unit.
This in particular checks every union-polygon vertex coefficient needed below.

For the unshifted(r,z) chart, all facet outward normals with at least one
positive coordinate, and the degrees of their exact modular common gcds, are

| Outward normal | Common initial-form gcd modulo p |
|---|---|
| (1,0) | 1 |
| (1,2) | 1 |
| (0,1) | 1 |
| (-3,4) | 1 |
| (-1,1) | 1 |

The finite-field gcd calculation includes all TEN initial forms, normalized
only by individual torus monomials. The explicit univariate polynomials and
their exact Q gcds are retained as well. The other two outward normals are
(0,-1) and(-1,0); they correspond to coordinates tending to zero, which does
not obstruct coordinate integrality. Shifted r+6 and r-2 charts are recorded
as additional checks, but are not required for this finite unlocalized model.

Consider any geometric point of A in an algebraic closure of Q_p. If r=0 or
z=0, Section1 identifies its coordinates explicitly as integral elements:
-1,0, and roots of the monic polynomial r^2-4r+2. Otherwise both valuations
are finite rational numbers. Suppose at least one valuation is negative,
and put n=-(v_p(r),v_p(z)).

If the n-exposed face of the union polygon is a vertex, some P_j has that
single initial monomial, with p-unit coefficient. All other terms have
strictly larger valuation, so P_j cannot vanish. If the exposed face is an
edge, n is a positive multiple of one of the five normals in the table.
Because all relevant face endpoint coefficients are p-units and all source
coefficients are p-integral, reduction of the lowest-valuation terms gives
the recorded initial equations at a common torus point over Fbar_p. Their
gcd1 rules out such a point. Interior points of normal cones are covered by
the vertex case, so no weight direction is omitted. This contradiction proves

    v_p(r)>=0 and v_p(z)>=0

at every geometric generic point, for every p-adic embedding.

In the finite Q-algebra A, the characteristic polynomials of multiplication by
r and z have as roots precisely these integral coordinate values, repeated
with their Artin multiplicities. Their rational coefficients are therefore
p-integral, so they belong to O[T]. Cayley--Hamilton makes r and z integral
over O in A, including its nilpotents. The image B' of B in A is consequently
a finite O-algebra.

## 3. Why the whole norm algebra is finite over O

It remains to include possible p-torsion. Let T be the kernel of B -> A.
Since B is Noetherian, T is a finitely generated B-ideal; all its generators
are killed by powers of p, so one common power p^N kills T.

The ENTIRE special fibre B/pB has independently verified dimension828.
Then B/p^N B is finite over O:
each quotient p^i B/p^(i+1)B is a quotient of B/pB. The finitely generated
B/p^N B-module T is therefore finite over O. The exact sequence

    0 -> T -> B -> B' -> 0

proves B finite over O. This argument handles both nilpotents and vertical
torsion; generic finiteness alone would not have sufficed.

The two completed exact-arithmetic modular solves are recorded in
`runs/constructed_norm_plane_p65521.json` and
`runs/constructed_norm_plane_p65519.json`. Both returned41 basis elements and
length828 in about11.3seconds, with175MB child RSS. The completed certificate
proves BOTH ideal inclusions, rather than only that the original equations
vanish in the returned quotient. Its primary manifest is
`runs/check_constructed_norm_basis_p65521.json`, with41 compressed lift
columns. A fresh independent replay checks those identities, every S-pair,
the exact source reduction and the staircase dimension.

## 4. A certified lower bound22 for the generic boundary length

`constructed_norm_boundary_jets.py --order8` forms two finite quotient algebras
over Q, using exact row spaces and no Groebner calculation.

At the rational boundary point use u=r,v=z+1 and truncate(u,v)^8=0. The
truncated ring has36 monomials. Images of all ten P_j and ALL their monomial
multiples span rank26, leaving quotient dimension10.

For the conjugate pair use u=r^2-4r+2,v=z and the relation

    r^2=4r-2+u.

The whole truncated ring is free of rank2 over Q[u,v]/(u,v)^8, with72 basis
elements r^e*u^i*v^j, e=0,1 and i+j<8. Images of all ten P_j and all their
basis multiples span rank60, leaving quotient dimension12. This treats both
conjugate roots simultaneously and makes no root-selection assumption.

For the lower bounds one only needs the22 independent cokernel functionals.
The script retains explicit right-kernel vectors of dimensions10 and12,
verifies every generator-multiple pairing is zero, and checks independence
through identity entries in distinct free columns. The truncations are
quotients of the corresponding local generic algebras, so their lengths give
lower bounds10 and12, without any assumption that the jet lengths have
stabilized. The points are disjoint, hence the total generic boundary length
is at least22.

The complete bounded certificate is
`runs/constructed_norm_boundary_jets_N8.manifest.json` and its part file;
the source-polynomial hashes, truncated images, all row labels, basis
relations and independent kernel vectors are retained. The run took0.89seconds
and54MB. Order6 gave21 and is kept as a separate preliminary computation;
only the order8 bound is used here.

## 5. Length accounting and the resulting count

The previously independently checked Hensel construction supplies806 distinct
generic sign-orbits with z*r*(r+6)*(r-2)!=0. Each is a point of Spec(A) by the
exact norm criterion and contributes at least one generic length. Section4
supplies at least22 additional lengths at the three disjoint boundary points.
Thus

    dim_Q A >= 806+22=828.

Since B is finite over the DVR O and dim_Fp(B/pB)=828, its generic rank is at
most828. Equality follows, and the torsion part is zero. Therefore B is free
of rank828, the generic boundary has exactly22 lengths, and the guarded
generic norm locus has exactly806 reduced points. These are exactly the806
previously constructed sign-orbits: there is no remaining generic length for
additional constructed parameter points or parameter multiplicity.

For each z!=0 there are exactly two distinct choices h with h^2*z=1, followed
by g=r*h. Consequently the constructed stage11 failure set has exactly1,612
distinct parameter pairs over Qbar. This does NOT assert that full normalized Gamma11 has
exactly1,612 pairs; the nonzero-offset branches remain separate finite sets
whose actual locations are still being investigated.
