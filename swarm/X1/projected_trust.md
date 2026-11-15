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
