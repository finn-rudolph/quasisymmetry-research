# Interval certificates for finite planar controls

This file describes the implication checked by `certify_control.py`. A completed
run with `passed:true` is necessary before citing a certificate. An implementation
test, an incomplete run, or a failed bound does not establish existence.

Fix a saved decimal center x0 for the planar S4 or S5 residual map F, with all unit
denominators nonzero. Choose m columns, where m is the number of retained
equations. Hold the remaining coordinates fixed at their exact finite decimal
values. Let S be the diagonal matrix of positive selected coordinate scales and
R a positive diagonal row scaling. Define f(y)=R F(x0+S y), with y in the closed
infinity-norm ball of radius rho. All scales and centers used here are exact
finite decimal rationals. Select an approximate inverse C, also interpreted as
an exact finite decimal matrix; its accuracy is checked, not assumed.

The script encloses f(0) and the entire Jacobian Df on this box. If its outward
bounds give

    beta >= ||C f(0)||_infinity,
    q >= sup_box ||I-C Df(y)||_infinity,
    q < 1,   beta+q rho < rho,

then T(y)=y-C f(y) maps the ball strictly into itself and is a contraction.
Banach's fixed-point theorem gives a fixed point y*. The bound q<1 also makes
C Df(0) nonsingular, so the square matrix C is invertible. Hence f(y*)=0.
This proves a real zero of every retained planar equation. By the reflection
embedding lemma it is also a zero of every retained general equation.

## Arithmetic and bounds

`interval_tower.py` uses mpmath's outward interval arithmetic. The 16-point
Fourier basis is expressed by exact integers and nested square roots, and the
small transverse harmonic inverse is computed over Python Fractions before
conversion to intervals. Unit inversions explicitly reject an interval
containing zero. Series arithmetic and automatic differentiation therefore
enclose the exact rational/algebraic map and its derivative. The differential
operator reconstruction is a linear identity and preserves interval inclusion.

Let A be the finite decimal approximation of Df(0) used to choose C. It need not
be an enclosure. Interval subtraction directly bounds E=sup_box||Df-A||.
The script uses q<=eta+||C|| E, where eta bounds ||I-CA||, and
beta<=||C|| ||f(0)||. These coarse norm-product estimates are sufficient when
they pass; failure of them says nothing about absence of zeros.

The approximate decimal product P=fl(CA) is computed at d digits. For normalized
unbounded-exponent decimal arithmetic, u=10^(1-d) is a conservative relative
error unit (larger than the nearest-rounding unit). The usual sum/product
error estimate bounds a length-m dot product by gamma_(2m+4)|C||A|, with
gamma_k=ku/(1-ku). The extra operations cover the final subtraction from I.
The script inflates the reported bound by a further factor2. Norms and sums
used in final inequalities are computed with ROUND_CEILING. Interval endpoint
upper bounds are converted from their exact binary mantissa/exponent tuples
using upward-rounded positive decimal operations, not ordinary float casts.

Finite decimal arithmetic in the point Jacobian, pivot selection, and inverse
construction supplies only the rational center/preconditioner choices. Those
choices do not need rigorous error estimates: the outward bounds subsequently
verify their adequacy.

The optional faster `directed_interval.py` backend performs every elementary
lower endpoint operation with an independent Decimal ROUND_FLOOR context and
every upper operation with ROUND_CEILING. Multiplication selects the minimum
of four downward products and maximum of four upward products, with equivalent
two-product shortcuts when both input signs are known. Reciprocal endpoints
are 1/upper (down) and 1/lower (up), and intervals containing zero are rejected.
Negation uses exact `copy_negate`. Fourier constants are initialized by the
mpmath interval construction above, then their exact binary rational endpoints
are divided in the appropriate directed decimal context. No ordinary rounded
transcendental value enters this backend. The inclusion proof therefore follows
by induction through the same expression tree. `check_interval_arithmetic.py`
also compares1000 random sign cases against exact Fractions, and the complete
K14 backend check compares all residual and Jacobian entries against higher
precision decimal evaluations. These tests supplement, not replace, the
directed-arithmetic argument.

The optional `arb_tower.py` backend uses Arb real ball arithmetic from the
python-flint package installed by the orchestrator (bulletin19:40). Its Fourier
constants are formed directly using Arb square roots, and its harmonic inverse
is initialized from exact Fractions. All elementary operations enclose the exact
result. `abs_upper().man_exp()` supplies an exact binary upper bound, converted
upward to Decimal as above. Backend choice does not change the contraction
argument. The certificate record identifies the backend actually used.

The accelerated Arb backend represents a Taylor multiplication by ordinary
`arb_poly` multiplication followed by retaining coefficients0..K. This is
truncated convolution, with no circular convolution or aliasing. Fourier
linear maps are evaluated using `arb_mat` products. The same directed ball
inclusions apply to these native operations. `check_arb_products.py` checks
both paths against exact integer products; `X1_ARB_SLOW=1` retains the scalar
implementation for comparison.

## Completed K14 certificate

`runs/certificate_control_K14.json` passed with Arb at140 digits. Safe coarse
bounds are rho=1e-40, ||C||<4085, eta<1.6e-132, E<6.3e-26,
q<2.6e-22, beta<1.1e-83. Thus beta+q*rho<2.7e-62<rho.
There are24 planar equations and24 selected variables. The fixed normalization
values are sig0=sig1=kap0=j1=P1=1. This is a validated computer-assisted
finite-jet existence CLAIM under the swarm's convention.

## Completed K75 certificate

`runs/certificate_control_K75.json` passed with Arb at320 digits, after the
point Jacobian was computed with the separate Decimal backend. There are268
planar equations and268 selected variables. Safe coarse bounds are

    rho  = 1e-150,
    ||C|| < 1.57e10,
    eta  < 2.3e-304,
    ||f(0)|| < 8.4e-297,
    E    < 1.15e-125,
    q    < 1.8e-115,
    beta < 1.4e-286,
    beta+q*rho < 1.9e-265 < rho.

The strict inequalities prove a real zero of all268 planar equations, and
therefore all677 general equations by the reflection embedding. The retained
degrees of Phi2,3,4,5 in the general tower are73,70,68,65. The same fixed
normalizations sig0=sig1=kap0=j1=P1=1 keep the axis and pressure nondegenerate.
The finite-jet nonsymmetry lemma in `control_nondegeneracy.md` applies.

The selected minor is invertible at the exact zero, so the finite-dimensional
implicit function theorem gives a local42-dimensional family when these four
free normalization coordinates are held fixed (46 if they are allowed to vary,
with sig0 still fixed). This dimension is for the finite planar system only;
it is not a count of an analytic or all-radial-orders family.

Reproduce with `X1_ARB=1 SW_TIMEOUT=3600 swarm/sw run X1
swarm/X1/certify_control.py swarm/X1/runs/decimal_N4_K75_pl1_extended.json 320
1e-150`, redirecting stdout into the runs directory. `X1_ARB_POINT=1` also
uses Arb to choose the point preconditioner and is faster; that choice is
subsequently verified by the same enclosure inequalities.

## Curvature-zero certificate path

The script also accepts a saved source with infl=true. It then uses the
regularized tower and dense forward automatic differentiation (the generic
differential-operator cache is not used). The five sine numerator point
rows proved identically zero in `planar_embedding.md` are omitted from the
square subsystem. Every other Phi and point row is retained. This is an
algebraic reflection reduction, not a numerical rank-based row selection.
All unit inversions, including w=sig'/s, receive the same interval checks.
The fixed normalization uses sig2 instead of sig1. The same contraction
argument applies, with a separate `_infl` certificate filename. No existence
claim for this path is made until an actual run passes its inequalities.

For S4, `X1_INFL_OPERATOR=1` replaces the dense Jacobian with the separately
proved Laurent reconstruction in `inflection_cache.md`: low columns and
constants use direct AD; high columns use a fixed linear interpolation of
monomial probes. This identity preserves interval enclosure on the entire
input box. Both exact finite-field entrywise tests and an independent
Arb/Decimal derivative inclusion regression passed before certificate use.

The generic-point implementation also accepts N5 sources. N5 output names
include `_N5` to avoid replacing an N4 certificate. `X1_CERT_FIX` may specify
which of sig1 (sig2 at an inflection),kap0,j1,P1 are held fixed; its default
is the original four-coordinate choice. Every one of these coordinates is
explicitly checked to exclude zero on the final box, even when it varies.
The contraction argument still requires full row rank in all retained
equations. A square subsystem alone cannot certify additional dependent-
looking rows unless their exact identities have separately been proved.

## Completed N5 K14 certificate

`runs/certificate_control_N5_K14.json` passed at240-digit Arb precision,
holding only j1=1 fixed (sig0=1 is structural). All28 planar equations are
included. Safe bounds are rho=1e-60, ||C||<7597, eta<6.5e-232,
||f(0)||<4.0e-121, E<6.7e-41, q<5.1e-37, beta<3.1e-117,
and beta+q*rho<5.2e-97<rho. Thus there is a real finite S5 K14 zero,
including Phi6 through degree2; by reflection all77 general equations
vanish. The full box keeps sig1,kap0,j1,P1 away from zero. Its pressure
coefficient is near-0.659916776. This is a computational existence CLAIM,
not an analytic/global field or a higher-Taylor-degree S5 solution.

## Completed curvature-zero S4 K75 certificate

`runs/certificate_control_K75_infl.json` passed with320-digit Arb arithmetic
and the proved Laurent Jacobian reconstruction. Of269 planar rows, exactly
five identically zero reflection point rows are omitted; all other264 rows
are included. Their selected264-column Jacobian is invertible throughout
the certified box. All physical unit parameters were allowed in selecting
the minor (sig0=1 and sig1=0 are structural); coordinates outside the
selected minor are fixed. sig2,nu0,j1,P1 each exclude zero on the box.
Safe coarse bounds are

    rho = 1e-120,
    ||C|| < 2.24e9,
    eta < 1.35e-305,
    ||f(0)|| < 1.253e-236,
    E < 3.167e-95,
    q < 7.10e-86,
    beta < 2.806e-227,
    beta+q*rho < 7.10e-206 < rho.

Thus a real curvature-zero S4K75 jet exists. Reflection embeds it into ALL
666 general equations, including all12 point constraints. The retained
Phi2,3,4,5 degrees are74,69,66,61. The saved center was independently
evaluated at380 digits in the general tower, with raw residual1.53111e-224.
The simple curvature zero and nondegenerate magnetic critical point follow
from sig2,nu0!=0. The corresponding finite-jet nonsymmetry lemma applies.
This control uses different lower data from the generic-point control;
no common analytic axis or global realization is claimed.

## Completed S5 K15 certificate

`runs/certificate_control_N5_K15.json` passed with260-digit Arb arithmetic,
including all34 planar equations and hence all92 general equations by
reflection. Every physical unit coordinate was allowed when choosing the
minor; the selected34 coordinates vary and the remainder are fixed.
All required units exclude zero. Safe bounds are rho=1e-80,
||C||<6.713e5, eta<1.146e-248, ||f(0)||<1.214e-174,
E<1.350e-63, q<9.1e-58, beta<8.148e-169, and
beta+q*rho<9.1e-138<rho. The independent260-digit general check has raw
residual1.21372e-163. Phi6 is retained through degree3.

The entire existence box has invariant coefficient
H0=-19.1729536683799756... +/-5.45e-75, excluding zero. Thus this is a
validated rank-two S5 finite jet. Its P1 is near+2.18103, while the earlier
K14 certificate had negative P1; no pressure-sign restriction is inferred.
Higher-degree S5 solvability and infinite radial completion remain open.

## Scope

Even a successful certificate establishes only this finite radial/Taylor jet.
It proves neither an infinite formal extension nor analytic convergence,
periodicity, axis closure, or compact nested tori. The required axis and pressure
parameters stay bounded away from zero throughout the box; the record identifies
which coordinates are held fixed. Any realized equilibrium with
these axis data would be outside the identically zero-parallel-current class
and outside continuous Euclidean symmetry, by `control_nondegeneracy.md`.
