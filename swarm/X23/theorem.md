# X23 proved statements and classification scope

All statements concern local real data. A formal germ means a real formal
power series at the indicated regular point. V(B) consists of divergence-
free vector fields v satisfying (sym grad v)B=0. “Exceptional” means that
this space contains a non-Killing field, not that a nonlinear nonsymmetric
quasisymmetric equilibrium exists. For symmetric vacuum data on U,
Killing fields form a six-dimensional subspace. In the pressure problem
the witness must first be flux-normalized as in X20; flux scaling of a
Killing field is not counted as magnetic asymmetry.

## 1. Finite differential-algebraic vacuum criterion

**Theorem A.** Let B=grad chi be analytic and harmonic, with
W=det(grad F,grad G,B)!=0 and with nonzero tracefree restriction T of
Hess chi to B-perpendicular at the center. The scalar reconstruction
h=B.v identifies V(B) with a constrained analytic connection on 36 jet
coordinates. Construct its constraints, curvature, and up to 30 rounds
of covariant row differentiation, obtaining a matrix M30 with 36 columns.
Then dim V(B)=36-generic_rank(M30). Thus B is exceptional exactly when
every 30-by-30 minor vanishes identically on a neighborhood.

The construction is explicit by finite differentiation, rational operations,
and row selection; a conservative bound is derivative order43 in B
(44 in chi). It gives differential identities on symmetric data, including
substitution B=(f_R,C/R,f_z) in the axisymmetric case. It does not replace
“identically” by vanishing at one arbitrary point and does not solve those
identities into an exhaustive list of families.

**Theorem B.** T cannot vanish on an open vacuum W!=0 patch. For analytic
vacuum data on U, analytic and formal V(B) have dimension at most36 even
when T vanishes at the center. The order-eight jet determination and
convergence statements require T(center)!=0; they are not asserted at
its zeros. In particular the finite angular/translation/screw spectral
reduction, including generalized modes, applies to the analytic solution
space throughout U. Local angular eigenvalues need not be integers.

Complete proofs and construction: `finite_criterion.md`. Evidence: written
proofs, no numerical input. General pressure finite type is not proved.

## 2. Full-space exclusion for homogeneous axisymmetric profiles

**Theorem C.** For aC!=0, none of the following symmetric vacuum profiles
has a non-Killing analytic or formal V(B) germ at any U center:

    chi=C phi+a rho^l P_l(z/rho),       l=2,3,4,5,
    chi=C phi+a rho^(-l-1)P_l(z/rho),   l=0,1,2,3.

Here rho^2=R^2+z^2, R>0, and P_l is the usual Legendre polynomial.
Euclidean changes of center/axis and arbitrary nonzero amplitudes are
included. The first l=2 class also permits an arbitrary b z term.
There is no invariance or spectral restriction on the unknown v.

The proof certifies one regular stage9 rank553 for each canonical profile,
then propagates a cleared analytic kernel-to-strain identity throughout
the connected spatial domain. A formal power-series nonzero-divisor
argument handles centers where that chosen minor vanishes. Similarity
reduces all amplitudes in a given homogeneous class to the canonical case.

Complete proof: `multipole_theorem.md`; independent proof/code audit:
`multipole_audit.md`. Evidence: exact Q ranks, from nonzero minors at
40009 and40031 plus X15's geometric upper bounds, and a written proof.
Reproduction: `multipole_certificate.py`; 16 cases recorded in
`runs/multipole_certificates.json`. No finite jet is asserted to be a field.

## 3. Entire separable vacuum family: full strain space

**Theorem D.** Every additively separable axisymmetric harmonic profile

    chi=C phi+g(R)+h(z)

on U has V(B) equal to the six-dimensional Euclidean Killing algebra,
for all local analytic and formal modes, without angular-invariance,
spectral, polynomial, or periodicity restrictions.
Equivalently, harmonicity gives

    chi=C phi+a(z^2-R^2/2)+b z+d log R+e,

and the result holds for all real parameters with aC!=0 (the other
parameter branches have W=0).

For the normalized family phi+z^2-R^2/2+d log R, two selected stage9
553-minor polynomials at spatial centers(1,1) and(2,1) have exact gcd
(d^2+1)^2 overQ. Thus every real d admits a spatial center with a regular
rank. The propagation lemma from Theorem C proves the full statement.
The gcd proof combines exact rational matrix-power ranks, exact Q(i)
nullities, and degree-preserving modular polynomial gcd; it does not
infer real-root exclusion from modular positivity.

Proof: `full_separable_theorem.md`; independent audit:
`full_separable_audit.md`. Evidence: exact characteristic-zero rank and
polynomial certificate, with independent equation assembly checked at
eight center/parameter combinations. Reproduction and saved outputs:
`full_separable_*.py`, `runs/full_separable_*`.

There is also an independent smaller proof for the invariant sector,
which applies even to local C^6 modes and formal germs. It gives only
the two axial Killing fields in that sector:

The invariant Taylor matrix through degree6 is84 by84; two exact Killing
vectors and a universal top-degree tail bound its rank by81. Exact
81-minor polynomials of degree42 at three spatial centers have gcd1 overQ.
For each parameter at least one center therefore has the required rank;
moving-center identities prove the actual/formal germ conclusion.

Invariant-sector proof: `vacuum_profiles.md`. Evidence: exact Q polynomial determinants,
gcd, symbolic strain/guard identities and written proof. Reproduction:
`vacuum_separable_certificate.py` and `vacuum_separable_check.py`; outputs
under `runs/vacuum_separable_*`.

## 4. Separated meridional modes with pressure: complete classification

**Theorem E.** Suppose a real axisymmetric MHS equilibrium has regular
flux representation with nonzero toroidal profile I(psi), and admits a
rotation-invariant mode

    v=A(R)e_R+R eta(R,z)e_phi+Z(z)e_z.

On U, if v is non-Killing, the background is exactly the known
hyperboloidal family, up to center/axis, sign, and constant field scale:

    t=sqrt(4(z-z0)^2-2R^2)>0,
    B=(2 sigma I(z-z0)/(Rt), I/R, sigma I/t),
    p=p0-3I^2/(2t^2),  I constant !=0, sigma=+1 or -1.

One mode, up to rescaling and addition of axial Killing fields, is

    v=R e_R+R eta e_phi-2z e_z,
    eta_R=-4 sigma(z-z0)/(Rt), eta_z=4 sigma/t.

Divergence reduces A,Z to A=aR+b/R, Z=-2az+c. The new Frobenius
compatibility calculation excludes b!=0 over the reals. Integrating the
remaining equations and imposing force balance gives the displayed
family; the other branch has rank-one invariants and constant pressure.
Consequently this whole mode class has no vacuum exception on U.

The displayed family has dp!=0, J.B!=0 and G,W!=0 throughout its real
patch. Its pressure surfaces are noncompact hyperboloids, not flux tori.
The family was known from X20; the enlargement and complete exclusion of
the additional separated-meridional possibilities are new here.

Proof and exact guards: `pressure_classification.md`; independent hand
audit: `finite_pressure_audit.md`; exact symbolic check:
`pressure_affine_check.py`, output `runs/pressure_affine_check.txt`.

## 5. What is not established

No new exceptional family, nonlinear nonsymmetric field germ, or toroidal
solution has been constructed. No claim is made that the known angular
vacuum families k^2=1,1/11, the inverse-Gaussian translation family, and
the hyperboloidal pressure family exhaust the exceptional set.

General nonseparable axisymmetric harmonic profiles, arbitrary invariant
mode shapes, non-invariant modes outside the certified classes, general
helical data, and general pressure finite type remain unclassified.
No codimension or finite-union theorem for the full exceptional locus is
proved. The new finite differential criterion reduces the vacuum question
but does not solve its nonlinear coefficient identities.

The full-mode extension of the separable theorem is included above.
All bounded computations have completed; final audit files and result.md
record the finished lane state.
