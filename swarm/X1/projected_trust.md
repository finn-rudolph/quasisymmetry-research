# Trust-region step for the projected residual

For a fixed scaled Jacobian A and residual r, minimize

    1/2 ||A z+r||_2^2, subject to ||z||_2 <= Delta.

If the minimum-norm unconstrained least-squares solution is feasible, it
solves this problem. Otherwise the constrained minimizer satisfies

    (A^T A + lambda I) z = -A^T r,
    lambda > 0,  ||z||_2 = Delta.

These conditions are sufficient by convexity: the positive multiplier
makes the quadratic Lagrangian strictly convex, and stationarity plus
complementarity gives the global constrained minimizer. The equivalent
dual formula used by `projected_trust.py` is

    z(lambda) = -A^T (A A^T + lambda I)^-1 r.

Multiplying by A^T A+lambda I proves the equivalence. In an orthogonal
singular-vector basis, each component is a constant divided by
sigma_i^2+lambda, so ||z(lambda)|| is decreasing in lambda and tends to
zero at infinity. Its limit at zero is the minimum-norm least-squares
solution. Thus positive bracketing and bisection locate the multiplier
when the unconstrained solution lies outside the ball. The implementation
returns the feasible bracket endpoint to relative radius accuracy1e-8.
Arithmetic, rank selection and the multiplier calculation are numerical;
this is a search method, not an interval certificate.

`check_projected_trust.py` checks a rank-deficient linear problem with a
genuinely active constraint. It passes the radius test, reduces the model
residual, and satisfies the damped normal equations below2e-134. It also
checks the unconstrained branch. This .03s algebra test does not establish
nonlinear convergence.

The separate physical experiment `solve_projected_trust.py` uses the full
projected Jacobian validated by `check_projected_tower.py`. It accepts a
trial only when the actual weighted squared-residual reduction is at least
one tenth of the model prediction; it shrinks the radius on rejection and
can enlarge it after a successful boundary step. Every trial refits all
affine variables and enforces the stated nonzero-unit guards. A near-root
exit still requires independent high-precision refinement. A failed or
slow run gives no universal obstruction or certified positive floor.

## A cheaper gradient-exact model (optional search variant)

Assume fixed positive row weights and coordinate scales, full column rank
of the affine block, and exact unconstrained affine least-squares refitting.
At such a point write the weighted projected residual as r,
Y for the scaled affine block, Z=(Y^T Y)^-1 Y^T, P=I-YZ, and L for the
scaled lower-data Jacobian before refitting. The full projected derivative
is B=P L+C with C=-Z^T (DY)^T r. Since Y^T r=0 and C has columns in the
range of Y, C^T r=0 and (P L)^T C=0. Consequently

    B^T r = (P L)^T r,
    B^T B = (P L)^T(P L) + C^T C.

Thus the cheaper model r+P L z has exactly the correct objective gradient
at a fully refitted point, though it omits a positive semidefinite part of
the Gauss-Newton matrix. It is not the full residual derivative away from
a zero. At a zero C vanishes. A trust ball and actual residual reduction
tests still govern every trial; no convergence or existence conclusion
follows merely from this gradient identity. This variant needs only the
ordinary Jacobian, with no affine-shift Jacobian evaluations.

`X1_PROJECTED_MODEL=gradient` enables it only in the separate trust solver.
The default `full` retains the complete derivative. Checkpoints record the
choice, and a candidate must pass the same independent zero checks.

## Optional correction using observed nonlinear model error

Given a trust step z, evaluate the actual refitted residual r_trial and
form e=r_trial-r-Az. The extra correction v minimizes
`||A v+e||^2 + lambda ||v||^2`, using the same nonnegative multiplier
lambda as the trust step. For positive lambda its formula is
`v=-A^T(AA^T+lambda I)^-1 e`; for zero lambda use a minimum-norm
least-squares solution. These follow from the normal equations exactly
as above. This corrects the observed linear-model error; e includes all
higher-order terms, so it is not asserted to be an exact second derivative.

Use the extra trial only when `||v||<=||z||/2`; project z+v radially into
the trust ball if necessary, then reevaluate all physical equations and
unit guards. Accept it only if its actual merit improves on the original
trial and its actual/model reduction ratio is at least0.1. The original
trial remains available. Thus this option can propose a more effective
step, but cannot weaken the residual acceptance rule. It supplies no
convergence theorem or obstruction.

`X1_PROJECTED_CURVATURE=1` enables it. `check_projected_curvature.py`
tests a curved two-equation example where Newton's linear model predicts
a zero but the raw Newton trial makes no improvement; the extra trial
reaches the actual zero. It also checks the positive-multiplier normal
equations. This algebra regression is not a nonlinear tower result.
