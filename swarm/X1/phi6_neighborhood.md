# A neighborhood exclusion and residual lower bound

The200-digit Arb run passed at raw radius1e-20 and proves a residual lower
bound greater than8.18e7. The certified S4 existence box is contained in this
neighborhood. The trial at1e-16 failed its enclosure test and makes no claim
there. Results: `runs/certificate_phi6_neighborhood.json` and `.txt`.

Arb's default pretty-print of the minor is deliberately coarse and displays
an interval containing zero even though the internal interval excludes it.
The positive bound is computed from `abs_lower()` of the internal interval;
its exact binary mantissa/exponent are saved for unambiguous reproduction.

Retain the planar S5 K14 coordinates, with sig0=1. Around the projection of
the generic K75 control center, vary every lower planar coordinate in a raw
infinity-norm box of radius rho. Allow c4 to be arbitrary; c5 and j5 are also
arbitrary and absent from Phi6. The pointwise nonzero unit denominators must
remain units throughout the box, which the interval backend checks.

Choose the three Phi6 coefficients (sin2z,s), (sin2z,s^2), (sin4z,s).
By the affine radial-weight lemma they equal b+a c4_1+c c4_2. Set

    ell = (a_1 c_2-a_2 c_1, a_2 c_0-a_0 c_2, a_0 c_1-a_1 c_0).

Then ell dot a=ell dot c=0 identically. Thus ell dot residual=ell dot b,
the augmented3x3 determinant. If interval arithmetic gives a uniform
positive lower bound m for |ell dot b| and an upper bound L for
sum_i|ell_i|, every choice of c4 has max_i|residual_i|>=m/L>0.
This proves non-extension throughout the specified lower-data box, without
assuming its points already satisfy S4. The script also checks that the
previously certified S4 existence box lies inside the new raw box.

All lower coordinates are allowed here, including the normalization data
sig1,kap0,j1,P1, provided the box keeps the units nonzero. Coordinates fixed
by planar reflection and sig0=1 remain fixed. This is a local exclusion in
that chart; it does not exclude other lower data, a nonplanar extension,
or a different branch. A failed enclosure at a larger radius establishes
no positive or negative mathematical conclusion there.
