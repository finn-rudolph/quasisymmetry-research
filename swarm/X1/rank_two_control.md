# The certified control is in the rank-two invariant stratum

Write F=|B|^2 and G=B dot grad F. In the closed-line chart B=lam(r) X_theta,
E=|X_theta|^2, lam=1+lam2 r^2+..., and E=E0+E2 r^2+... with E1=0.
Thus F0=sig^2, F2=E2+2 lam2 F0, G0=F0' and
G2=F2'+lam2 F0'. The coefficient of r dr wedge dtheta in dF wedge dG is

    H=2 [F2 F0'' - F0' F2' - lam2 (F0')^2].

This follows directly by differentiating the two expansions. No quasisymmetry
definition is strengthened or changed. A nonzero H(0) proves that the finite
jet is not a rank-one jet; any exact local realization would have rank two
at sufficiently small nonzero radius near that axis point.

`check_rank_two.py` evaluates H(0) on the ENTIRE scaled-coordinate box of the
K75 S4 existence certificate, using320-digit Arb arithmetic. The result is

    H(0) in [-89.2803416768259302013... +/- 2.00e-145].

Since the box contains an exact S4 zero, its invariant two-form jet is nonzero.
This is a validated computational CLAIM (`runs/check_rank_two.txt`). It is
not an analytic/global field and does not prove later radial solvability.

The later curvature-zero K75 existence box has
H(0)=-21.8276179960043506... +/-5.07e-117, excluding zero on the ENTIRE
certified box (`runs/rank_two_K75_infl.txt`). This is a validated rank-two
finite jet at a simple curvature zero. The earlier numerical K18 control
had H(0) approximately-23.94151304 at its different saved center.

The separate S5 K14 existence box is also rank two. The generic formula
above evaluated over its ENTIRE certified box gives
H(0)=-81.814127348584... +/-8.59e-55, excluding zero. This is a validated
computational CLAIM (`check_saved_rank_two.py`, `runs/rank_two_N5_K14.txt`).

The later S5K15 existence box has
H(0)=-19.1729536683799756... +/-5.45e-75, likewise excluding zero on the
entire box (`runs/rank_two_N5_K15.txt`). It has a different lower center,
including positive P1, and is also a validated rank-two finite jet.

Consequently rank-one theorems requiring dF wedge dG=0, including the new
X10 compact-torus result, do not exclude these control jets. Neither pressure
degeneracy nor a rank-one invariant stratum explains the generic-point
positive control. The remaining special feature used here is reflection
planarity and the finite radial truncation.
