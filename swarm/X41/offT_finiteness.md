Last updated 2026-11-22 22:33 by X41 (Codex), moving-family assistant

# Finiteness on the remaining nonzero-offset chart

Evidence: exact rational polynomial row identities, exact integer univariate
determinants, a certified global degree bound, and the proof below. This
new source chain still awaits independent replay. No characteristic-zero
claim in this proof depends on a modular empty-status result.

Let M(A,B,r,z) be the14x3 matrix of necessary linear equations in the
three low-normal offsets, from `scaled_offset_module_cubic.json.gz`.
The original normalized incidence makes M*(U,V,W)^t=0. Assume

    z*r*(r+8)*(r+16)*(r-2)*(r-8) != 0,
    T*A18*(7r+z-24)*(r-3) != 0,
    (U,V,W) != (0,0,0).

T and A18 are the explicit linear-A polynomials in the companion
finiteness notes. Set H=7r+z-24. Thus every3x3 minor of M vanishes.

**Lemma.** The parameter projection of this rank-drop locus is finite.
Consequently the original nonzero-offset incidence on this chart also
has finite parameter projection. The lemma does not assert that its
finite candidate set is empty, nor does it yet list the points.

## Four exact parameter polynomials

All B-free row constructions below use polynomial combinations of
the original rows or their B multiples. Cross multiplication by a pivot
may weaken a necessary condition where that pivot vanishes, but it
never invalidates necessity. No pivot polynomial is inverted. The only
removed common factors are nonzero rational constants and products of
the displayed localization units. Every identity and division is
retained in the row traces.

The first prolonged B-free construction gives four distinct primitive
rows. Before taking their primitives, the exact contents are
T*H/224 for row_18-type rows and (r-3)*T*H/224 for row_27-type rows.
The four3x3 determinants have common factor

    nonzero rational scalar * r*(r+8)²*A18².

Divide this factor, valid on the stated chart, to obtain A-polynomials
C0,C1,C2,C3 of degrees13,14,16,17. The actual determinants, common
factor, row contents and quotients are in
`scaled_offset_bmodule_support.json.gz`. The two necessary parameter
equations

    R1 = Res_A(C0,C1),
    R2 = Res_A(C0,C2)

are retained as their explicit Sylvester matrix constructions; their
large bivariate expansions are not required.

A complete localized B² prolongation gives another necessary A-polynomial
L, of degree18. Its source identities are in
`scaled_offset_bmodule_local.json.gz`; the actual determinant and its
allowed removed factors are in `scaled_offset_bfree_local_minors.json.gz`.
Together with that file's degree13 first cofactor, it gives a third
necessary resultant R3. Its first cofactor differs from C0 by at most
a nonzero rational normalization, which is immaterial; alternatively
take the file's two coefficients as the literal definition of R3.

A complementary degree2 source-row pivot profile gives another
necessary A-polynomial J16 of degree16. The complete exact trace is
`scaled_offset_bmodule_profile74.json.gz`, and its selected determinant
is in `offT74_profile_minor.json.gz`. This supplies

    R4 = Res_A(C0,J16).

The modular calculation that suggested this pivot order is not an input
to the characteristic-zero theorem. Only the subsequently checked
polynomial row operations are used. In particular no background factor
is divided because it happened to be a modular unit.

At any actual point on the stated chart, all polynomials in each
resultant pair vanish at its finite A coordinate. Thus R1=R2=R3=R4=0.
This implication holds even where an A-leading coefficient drops: the
Sylvester determinant still vanishes at a common finite root. No
unlisted A-leading or B-leading guard is introduced.

## A global degree bound for R1

R1 is a27x27 Sylvester determinant. The exact assignment dual bound for
its z-degree is380. Form its weighted leading matrix N0(r), using the
row and column dual weights; the coefficient of z^380 is det(N0(r)).
The leading matrix has polynomial entries in r and a rigorous determinant
degree bound81, obtained by summing row degree maxima. Exact rational
evaluations at all82 distinct integers r=0,...,81 give determinant0.
Therefore det(N0) is the zero polynomial and

    deg_z(R1) <= 379.

The source assembly, every assignment inequality, the degree81 bound and
all82 exact determinant evaluations are certified by the root-owned
`bfree_leading_identity.py` and `runs/bfree_leading_identity.json.gz`.
The exact r=5 pencil has degree379, so this global bound is attained.
This is a polynomial identity proof, not an inference from a few
specializations or modular rank estimates.

## Exact pencil gcds exclude all surviving curves

`scaled_offset_resultant_pencil.py` constructs each Sylvester matrix from
its exact source cofactor polynomials. It evaluates either r=5 or z=1,
clears only rational integer-row denominators, and uses exact Bareiss
division to compute the univariate determinant. Its per-pencil
checkpoints retain every coefficient. The four pencils have degrees

| Parameter fixed | R1 | R2 | R3 | R4 |
| --- | ---: | ---: | ---: | ---: |
| r=5, polynomial in z |379|436|497|490|
| z=1, polynomial in r |601|697|780|814|

The exact r=5 gcd is a nonzero constant. Its chain has degrees
379,294,85,0. The exact z=1 gcd is, up to a nonzero rational scalar,

    r^6*(r-2)^2.

The coefficient-level gcd computations and source hashes are retained
in `offT_r5_gcd.json` and `offT_z1_gcd.json`, with their log files.

Suppose an irreducible common factor F of all four global R_i had
positive z-degree. Since F divides R1 and R1 attains its full z-degree
at r=5, neither F nor its complementary factor can lose z-degree there.
Thus F(5,z) would be nonconstant and divide all four r=5 pencils,
contradicting their constant gcd.

Every common global factor must therefore depend only on r. Such a
factor survives unchanged at z=1 and divides r^6*(r-2)^2. Hence every
common curve of the four global parameter polynomials is contained in
r=0 or r=2. Both lines are excluded by the original parameter guard.
After removing them, the common zero set is zero-dimensional and finite.
This proves the lemma. No global factor stripping is inferred merely
from a factor appearing on a slice, and no corrected r-degree bound is
needed for this vertical-factor step.

## Connection to the other cases

The T=0 branch is finite by `scaled_offset_T_finiteness.md`, independently
replayed in `T_finiteness_audit.md`. The A18=0,T!=0 branch is finite by
`scaled_offset_A18_finiteness.md`. Root separately handles H=0 and r=3.
The original parameter-guard lines and h=0 also have their own proofs.
The offset-zero candidate family is separate from this module argument.
Together those case statements address the complete normalized incidence;
this note alone claims only the explicitly stated remaining chart.

All exact local jobs completed within their10800-second allowance. The
largest univariate pencil took65seconds and78MB; later pencils remained
below82MB. An exact result was saved after each pencil. No timeout or
memory interruption is used as a mathematical conclusion.

## Replay manifest

`offT_finiteness_manifest.json` lists stable source and certificate
hashes. The essential sources are the original cubic linear module,
the first B-free and prolonged traces, the localized B² trace, and the
complementary degree2 pivot trace. Intermediate modular diagnostics,+large failed-to-shrink pencil factors, and the full B³ exploratory
trace are not required for this theorem. They remain separate records
explaining the choice of the final exact certificates.
