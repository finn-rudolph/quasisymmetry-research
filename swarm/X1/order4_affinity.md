# Affine fourth-order data in planar S5

Fix all axis, order2 and order3 data in the generic-point tower, with all
axis unit denominators nonzero. Then the full residual system through
Phi6 is affine jointly in g4(s), the two sine c4 constants, P3 and lam4.
The new c5,j5 are absent from Phi6 by `planar_odd_constants.md`.

Proof. The equation for T4 is linear in g4,c4. The normal equation for X4
uses X4 only against the order0 tangent; its nonlinear terms involve lower
radial orders. The mean force equation has P3 and lam4 linearly and no
product of either with X4: their radial weights are4, so such a product
would have weight8. The Jacobian equation likewise solves linearly for the
remaining X4 component, with a denominator depending only on axis data.
Thus X4 is affine in the listed data. The equations constructing X5 and
Phi6 cannot contain two X4 factors: their original radial weights would
sum to8, exceeding the available total weight6. They also cannot contain
a product of lam4 with X4. Hence X5, and then Phi6, are affine in these
data. Phi5 is affine for the same reason, and earlier Phi equations do not
depend on them. Differentiation in theta and Fourier projection are linear
and preserve the statement at every valid Taylor degree.

Consequently fixing lower data reduces extension by these entire fourth-
order functions/constants to a linear consistency test. Inconsistency is
only an exclusion for those lower data, not for all planar lower data.
Numerical tests must still check every residual after the affine update.

`check_order4_affinity.py` passed finite random perturbation identities exactly
at K14 andK30 for both primes65537 and786433. The recorded cases include
every residual row, not just Phi6 (`runs/check_order4_affinity.txt`).
