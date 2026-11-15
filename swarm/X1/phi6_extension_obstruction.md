# Particular S4 controls need not extend to Phi6

`certify_phi6_failure.py` PASSED at360-digit Arb precision. The augmented
minor is enclosed in

    [-31894840718139.1667523641112221329394... +/- 2.22e-117],

which excludes zero by a wide margin (`runs/certificate_phi6_failure.json`).
This is a validated computational CLAIM for the specified lower-data box,
not a universal obstruction for the varying-B0 branch.

Keep all planar input functions and profile constants below radial order4 in
a specified box. Also keep g4, P3 and lam4 in that box, but allow the two sine
constants c4 to be arbitrary. Introduce arbitrary planar c5,j5. Phi6 is
independent of c5,j5 by `planar_odd_constants.md`. It is affine in c4: c4 first
appears linearly in X4; building X5 and Phi6 can use at most one factor X4,
because two such factors already have radial weight8, beyond those expressions.
The denominators in the elimination depend only on axis data, not on c4.

Consequently any four retained Phi6 coefficients have the form b+A c4, where A
has two columns. A nonzero3x3 minor of the augmented matrix [A b] rules out a
common zero of those four coefficients for every choice of c4. A rigorous ball
evaluation of that minor separated from zero throughout a lower-data box
proves the same no-extension statement for every point of the box.

`certify_phi6_failure.py` applies this test to the scaled-coordinate box of the
K75 S4 contraction certificate, using the coefficients sin(2z)s, sin(2z)s^2,
sin(4z)s, sin(4z)s^2. It maps all available lower coefficients into N5,K14,
sets c4=0 for the affine base, differentiates with respect to its two sine
coordinates, and evaluates the augmented minor at360-digit Arb precision.
An exact S4 zero supplied by the control certificate lies inside this box.
Thus a successful exclusion proves that this zero cannot be prolonged by
only changing c4,c5,j5. It says nothing about S4 zeros with different lower data,
and it does not exclude a general nonplanar extension outside the reflection
subspace.
