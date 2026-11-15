# Independent review of the s0_1 rational point and local dimensions

Reviewed by X29's certificate helper independently of the author of
`s0_point_theorem.md`. The proof and `s0_point.py` were read in full.
No duplicate matrix-rank computation was run by this reviewer.

## Accepted statements

The exact rational point construction is valid. With the affine Killing
witness fixed, u(chi)=1 is linear in the harmonic coefficients. The
script solves each homogeneous equation by exact rational augmented
row reduction, checks consistency and a one-dimensional kernel, and
then checks every original raw equation. Its separate polynomial
differentiation expands harmonic terms explicitly, checks the same
equations through the correct degrees, and computes W independently.
Thus this is a direct exact finite-jet certificate, not an inference
from an optimizer or modular solvability.

The seven-dimensional active-core family at each prime is checked as a
polynomial identity after setting the four listed variables to zero and
reducing rankW*iv_rankW=1. This is stronger than checking a sample point.
The rank-five Jacobian in twelve variables then gives local dimension
seven and smoothness at that point. The contained smooth family and
the core have equal local germs there. No characteristic-zero claim is
being inferred for modular coefficient lists.

The full characteristic-zero dimension argument is also correct:

* The fixed-witness potential space through degree eleven is affine of
  dimension nine, one homogeneous harmonic freedom at degrees 3..11.
* The exact tail space at levels 10,11 has dimension twelve: eight pure
  level-11 symbol directions and four level-10 directions whose first
  transfer vanishes and which therefore have level-11 responses.
* Their intersection consists precisely of the two potential freedoms
  in degrees ten and eleven. The sum has dimension nineteen.
* This sum is an exact affine solution family. A varying potential
  coefficient of level at least three cannot couple to a witness tail
  of level at least ten before level twelve; tail-tail products also
  occur beyond eleven. The low coefficients are fixed.

Consequently the 494-column rational raw Jacobian has rank at most 475.
The script constructs that Jacobian from the original rational bilinear
assembly, reduces coefficients explicitly modulo each prime, and records
a nonzero 475-square minor with original row/column indices. These
minors give the matching rational lower bound. No modular upper-rank
inference is used.

Finally, the implicit-function argument proves equality of the real
solution germ with the affine family. The algebraic argument is valid
as well: if J is the ideal of the affine family and I the raw equation
ideal, I is contained in J; the rank minor makes the classes of I span
J/mJ at the rational point. Since J is a linear regular ideal,
J intersect m^2 = mJ, so the Jacobian/conormal identification used in
the proof is justified. Nakayama gives I_m=J_m. The rational local ring
is therefore regular of dimension nineteen.

## Scope retained

The conclusion is local on the single fixed second-jet slice
(1,1,1,1,-1), with W=-4 at the base point. The affine family includes
finite-stage tail coefficients that need not extend. It does not produce
a nonsymmetric germ, establish rigidity when the second jet varies, or
classify distant components. With these qualifications, Propositions 1
and 3 and the two finite-field active-core conclusions are accepted.
