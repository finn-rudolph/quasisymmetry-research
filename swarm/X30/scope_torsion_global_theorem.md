# All-eta exclusion of the pure torsion mode2 first variation

**Evidence: LEMMA, exact characteristic-zero algebraic proof.** Exact
rational resultants and degree-preserving finite-field Bezout identities
are used as certificates. No numerical residual or sampled parameter
value enters the proof.

Use the formal P5 near-axis system of X28 with B0=g=1, unit circular
base, sigma0=0, stellarator symmetry, real eta*nu!=0, and the
phi-independent particular beta branch through radial degree3. Assume
the first axis variation has pure toroidal mode2, zero curvature
variation, and nonzero torsion variation. Then **there is no quadratic
extension in axis amplitude**, for any real eta!=0, nu!=0 or pressure
profile. Arbitrary second-order geometry and scalar-profile corrections
are allowed. The same obstruction extends to lower first Fourier modes
when mode2 is the highest first mode and its top component is pure
torsion, by the highest-mode lemma in `scope_audit.md`.

The corresponding normalized retained algebraic system has no complex
point with xy!=0, a stronger coefficient statement than the real
physical exclusion. This is a finite formal obstruction, not a universal
nonexistence theorem for quasisymmetric fields.

## 1. Exact reduction, including every possible lower datum

Write x=nu^2, y=eta^4 and use the normalized variables in
`scope_audit.md`, Section7. Rescaling the nonzero perturbation amplitude
sets the first torsion coefficient to nu/eta^2, while its curvature
coefficient remains zero. The first-harmonic equations are the
coefficients of w in the original curvature-amplitude-one equations;
the doubled-harmonic forcing is their quadratic coefficient of w, with
the two arbitrary second-order geometry columns retained. This exact
extraction is proved and independently checked in `scope_chart_cover.md`,
Section2, `scope_torsion_all_eta_export.py` and its audit.

The first-order equations are solved globally on xy!=0. Their order2
determinant is -48xy. Order3 has rank3, with pivot determinant
-331776x^2 y^5 and a single pressure compatibility fixing

    p=[(85x^2+52x)y^2-(82x^2+48x+8)y+8x-3x^2]/(12y^2).

Its remaining one-dimensional kernel, parametrized by K, is

    (-(y-1)/(4y), (y-3)/(24y), (y+1)/(2y), 1)

in (c31,c33,J,K). The order4 matrix in its four new scalar variables
and this free K has determinant642105999360x^2 y^13. Thus every scalar
datum is uniquely rational in x,y, with denominators only nonzero
constants and powers of x,y. There is no omitted denominator stratum.

Substitution makes all eleven first-order equations identically zero.
Conversely their nonzero pivots and the pressure compatibility force
exactly those substitutions. The six doubled-harmonic equations have
the form

    A_i(x,y) K2+B_i(x,y) T+C_i(x,y)=0, i=0,...,5.

After clearing only the known nonzero row denominators, their exact
integer coefficients are the six equations in
`runs/scope_torsion_reduced_system.json.gz`. The independently verified
reduction and full rational substitutions are documented in
`scope_chart_cover.md`, Section3. In particular the source audit checks
every original equation, rather than merely comparing producer outputs.

## 2. Four necessary augmented minors

Let M be the six-by-three matrix with rows (A_i,B_i,C_i), in the order
of the reduced system. Consistency in the two geometry unknowns K2,T
requires every three-by-three augmented minor to vanish, even if the
two geometry columns have rank less than2.

Select

    f0 = primitive minor(rows0,1,2),
    f1 = primitive minor(rows0,1,3),
    f2 = primitive minor(rows0,1,4),
    f4 = primitive minor(rows0,2,3).

Here "primitive" removes only a common x power, a common y power, and
nonzero rational content; it removes no other polynomial factor. Those
monomials are units in the declared xy!=0 domain. The four polynomials
have bidegrees in (x,y), respectively,

    (7,9), (8,11), (9,11), (9,10),

and59,87,89,83 nonzero terms. Their full integer coefficients and removed
factors are the records with row labels above in
`runs/scope_torsion_minors.json`. This exact sparse data defines the
polynomials completely. `scope_torsion_minors.py` assembles every
determinant by its six signed products and exports all20 minors; only
the four listed are needed below.

## 3. Three exact resultants force y=1

Form the characteristic-zero univariate signed resultants

    R01(y)= Res_x(f0,f1),
    R02(y)=-Res_x(f0,f2),
    R04(y)=-Res_x(f0,f4).

They are stored exactly, including all integer coefficients, in
`runs/scope_torsion_resultant_x_0_1.json`, `_0_2.json`, `_0_4.json`.
The signs above are relative to the conventional Sylvester determinant
and were independently checked by direct exact Sylvester/Bareiss
determinants. They record the returned polynomial convention of the
producer `scope_torsion_resultants.py`, which computes over Q[y], with no
specialization of y. Each run took about1.9s. A common x root of the
four minors forces all three resultants to vanish: this is the defining
Sylvester determinant property and remains necessary if a leading
x coefficient vanishes at that y.

Put G(y)=y^18(y-1)^4. Exact polynomial division gives

    R01=c01 G H01,
    R02=c02 G H02,
    R04=c04 G H04,

with nonzero rational constants c_ij and primitive integer polynomials
H01,H02,H04 of degrees94,88,93. They have no common complex root. Here
is a compact certificate of that characteristic-zero assertion.

Reduce modulo101. All three degrees are preserved. The JSON object
`runs/scope_torsion_global_certificate.json` gives the complete ascending
coefficient arrays of H01,H02,H04, their reductions, and three finite
coefficient arrays U01,U02,U04 satisfying

    U01*H01+U02*H02+U04*H04=1  in F101[y].

`scope_torsion_global_certificate.py` verifies this identity by exact
polynomial multiplication and addition. If the three primitive integer
polynomials had a common nonconstant rational factor, degree preservation
of each product would preserve the degree of that primitive common
factor modulo101. It would then divide the displayed1, a contradiction.
Thus their gcd over Q is1, and they have no common root over C. This
argument is why the modular calculation certifies a characteristic-zero
claim rather than merely reporting emptiness at one prime.

If all four minors vanished at (x,y), all R_ij(y) would be zero. Since
the H_ij have no common root, G(y)=0. The standing guard y!=0 leaves
only y=1.

## 4. The remaining y=1 point is excluded without a new hypothesis

Directly specialize f0 and f1 at y=1. Removing nonzero rational content
gives polynomials a(x),b(x) of degrees5,6, with no removed x power. Their
full integer coefficients and their reductions are stored in the
`special_y1` records of the same compact certificate. They are the
degree5/6 obstruction pair also encountered in the eta=-1 torsion-only
proof; no geometric inference from that earlier theorem is needed here.

Modulo101 both degrees are preserved and the ascending arrays
`special_y1_bezout_ascending` give u,v with

    u*a+v*b=1  in F101[x].

The same degree-preserving argument proves gcd_Q[x](a,b)=1. Hence f0
and f1 have no common complex root at y=1, including x!=0. This
contradicts the necessary minor vanishing from Section2 and completes
the proof. QED.

## 5. Reproduction, verification chain and scope

Every exact coefficient needed for this finite proof is recorded in the
named JSON files; there is no dependence on ignored caches or numerical
rank choices. The core certificate command is

    SW_TIMEOUT=10 swarm/sw run X30 swarm/X30/scope_torsion_global_certificate.py

It verifies the quotient divisions, all five preserved univariate
degrees, and both Bezout identities. Its recorded execution took0.23s.
The producers of the minors and the three exact resultants are separately
reproducible with `scope_torsion_minors.py` and
`scope_torsion_resultants.py --pair 0,1 --variable x` (then0,2 and0,4).
All computations use the lane runner and write only X30 artifacts.

The source extraction and full first-order/quadratic coefficient
substitution have independent audits. The separate global audit
`audit_torsion_global.py` passed in 0.472 seconds, as recorded in
`runs/audit_torsion_global.json` and `.txt`; its written argument is
`audit_torsion_global.md`. It checks the raw 17-row extraction, all
11 first-order and six quadratic substitution identities, the four
selected augmented minors, three rational resultants using FLINT and
direct exact 15-by-15 or 16-by-16 Sylvester determinants,
the exact quotient identities, preserved degrees, and both modular
Bezout certificates. It also explicitly verifies the possible sign
convention between the two resultant implementations; multiplication
by a nonzero rational scalar has no effect on the common-root proof.

The particular beta branch is essential, unless forced by nonresonance
or the moving-transform lemmas. The proof requires a circular base,
stellarator symmetry, nonzero eta and nu, and a pure leading torsion
mode2 with zero leading curvature. It does not settle the nonzero-first-
curvature all-eta charts, other modes, asymmetric bases, the zero
transform limit, or the existence of an exact spatial equilibrium.
