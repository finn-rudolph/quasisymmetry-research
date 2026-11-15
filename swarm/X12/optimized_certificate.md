# Validating a normalized stage9 point near an optimized endpoint

This document describes a computer-assisted existence certificate, not its
numerical outcome. A successful validate_best.py run is required to
instantiate it. It does NOT certify a stage10 zero.

Fix B0=e_z and u0=(a,0,1), with a retained among the free/dependent low
coordinates. Stage9 has645 equations. The exact divergence identity removes
84 z-bracket coefficients with positive z exponent (X3's certificate proves
equivalence); the constant dot equation is identically zero in this gauge.
There are560 remaining polynomial equations. Add the physical normalization
||Hess chi(0)||_F^2-1=0, giving561 quadratic equations.

HP's QR selects561 dependent variables; hold the other coefficients at the
specified decimal values. The five fixed canonical first-jet entries are
never among the dependent variables. The finite jet center x0 is defined
by110-digit decimal strings, interpreted as exact rational numbers. All
residual and Jacobian calculations for the certificate use outward Arb
arithmetic on these decimal values, independently of midpoint optimization.
The equations use the exact rational harmonic continuation formula.

Let f be the561 square polynomial system, A=Df(x0), and C a fixed matrix
of exact dyadic midpoints of an Arb inverse. The inverse's accuracy is not
assumed. The script explicitly bounds

    Y >= ||C f(x0)||_infinity,
    Z >= ||I-C A||_infinity,
    H >= ||C||_infinity * max_i sum_jk |f_i,jk|.

The Hessian bound includes only dependent-variable pairs, and is constant
because f is quadratic. The physical Hessian map used in the normalization
is checked against the independent exact factorial harmonic basis during
the certificate; no float reconstruction supplies a proof coefficient.

For rho=1e-40, verify q=Z+H*rho<1/2 and Y+q*rho<rho. Then x->x-C f(x)
is a contraction of the closed infinity ball into itself. Also Z<1 shows
C A invertible and hence C invertible. Its unique fixed point is therefore
a zero of f. The divergence identity restores all discarded stage9 rows;
the constant dot row holds exactly. This proves a real normalized stage9
jet within the specified square-slice ball.

The entire594-coordinate box of radius rho is then checked for G!=0 and
at least one component of grad F cross grad G separated from zero. Origin
B, Hess chi and third derivatives are assembled directly from exact
factorial harmonic polynomials, not float derivative maps. For symmetry,
form the six coefficient columns of K.chi for translations and rotations,
using its nonconstant monomials of degrees1..4. A six-row determinant
separated from zero on the whole box excludes a nonzero Euclidean Killing
symmetry of the magnetic jet. This uses [K,grad chi]=grad(K.chi) for K Killing.
Float QR only chooses the minor; the determinant proof uses exact rational
coefficients and outward Arb arithmetic.

The output center file can be passed to row_certificate.py. If that script
proves nonextension on a box at least as large as rho about the same center,
the exact real normalized stage9 solution just certified has no stage10
extension. The lower-bound argument is in extension_certificate.md. This
combines existence, nondegeneracy/nonsymmetry, and a local extension
obstruction without misidentifying a small numerical residual as a zero.
Neither certificate covers the entire stage9 family or any toroidal field.

The same bounds imply the square Jacobian is invertible at the certified
zero (||I-C Df||<1 throughout the ball). There are589 variable entries after
the five canonical constants are fixed, and561 independent constraints.
The implicit-function theorem therefore gives a smooth28-dimensional local
family in this normalized slice. Any certified open nonextension box around
this point excludes an open part of that family, not just a rounded point.

## Instantiated certificate and extension obstruction

`runs/optimized_certificate.json/txt` PASSED at120 digits, with coarse
outward inequalities

    Y<1.290e-75, Z<2.095e-111, ||C||_infinity<1.836e7,
    H<2.412e11, q<2.412e-29, Y+q*rho<2.412e-69, rho=1e-40.

The whole box has G near-.1175328206, nonzero invariant-cross components
near-.0168738333 and-.0377234445, and a six-row Killing minor near.0018145056,
all interval-separated from zero. The independent exact factorial Hessian
map check passed. Hence the normalized real rank-two nonsymmetric stage9
zero and its smooth28-dimensional normalized local family are validated.

At this fixed exact lower jet, the proved metric formula in compatibility.md
computes the global minimum over all186 new level10 coefficients. Outward
calculation over the entire existence box gives

    min_y ||W E10||_2 in
    [3.8289111386838410821061225207e-9 +/-7.35e-38].

This is `certificate_bounds.py`, with output
`runs/optimized_extension_minimum.json/txt`. It evaluates R*C*E10 on the
existence box, using the constant canonical compatibility metric. At the
exact stage9 zero the syzygies vanish, so the minimum formula applies.
The fixed new coefficients saved in the center file give a raw maximum
residual<3.596e-8 and weighted residual<3.8290e-9 at the actual zero.

This strictly positive minimum is ONLY over the new level10 coefficients
with the entire lower jet fixed. It is not a minimum over the stage9 family
and does not fulfill case(b) of the mission.

A separate direct-row certificate, allowing all594 lower coefficients to
vary, proves raw maximum residual>1.067e-8 on the radius1e-10 infinity box
about this same center, for arbitrary new186 coefficients. At radius2e-10
it still proves>5.635e-9; radius5e-10 is inconclusive. These results are in
`runs/optimized_row_certificate.json/txt` and follow the proof in
extension_certificate.md. In particular the exact normalized stage9 zero
just certified has no stage10 extension, and an open portion of its local
normalized family is excluded too.
