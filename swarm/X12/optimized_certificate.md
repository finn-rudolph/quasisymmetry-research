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
