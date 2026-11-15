# Stage-9-constrained stage-10 search

The numerical manifold solver addresses the slow narrow valleys of the
full-residual method. Stage9 equations are constraints, and only level10
equations are minimized. Its mathematical Hessian is the affine-fiber
identity proved in X5/reduced_hessian.md, specialized as follows.

Fix B0 and the residual rotation gauge and let x be the135 remaining
level<=5 coordinates (including free |u_perp|). Put high levels6..9 in y,
and level10 in z. Stage9 is affine in y; the new equations are affine in
(y,z). The normalization ||Hess chi||=1 is added as a constraint.
At the tested regular points, the constraint high block has rank435, with
19 invisible/high-fiber directions. Together with186 new variables these
provide205 directions, of which185 affect the new equations. The feasible
low tangent space has dimension9. These are numerical ranks, not a claim
that they hold on every stratum.

At a feasible, fiber-optimal point let T be an orthonormal basis for the
low tangent, V a full tangent lift with low block T, and W the active
high-fiber basis normalized by (Df W)^T(Df W)=I. V is adjusted so Df V
is orthogonal to the fiber image. Let lambda solve

    Df^T r-Dc^T lambda = (T g,0), g=(Df V)^T r.

For R=Hess(r.f-lambda.c) with r,lambda frozen, the exact reduced Hessian is

    H=(Df V)^T(Df V)+V^T R V-(V^T R W)(V^T R W)^T.

Reason: differentiate constraints twice to obtain the Lagrange correction
-lambda.Hess c; in low geodesic coordinates the remaining low acceleration
is normal to the tangent. Minimizing the second variation over high-fiber
derivatives takes the Schur complement of its identity high-high block,
producing the final negative square. This also accounts for derivatives of
the moving fiber image. The full proof and hypotheses are in the cited X5
file; in this application the equation Hessians are exactly quadratic.

`manifold.py` calculates the multipliers using separated high and projected
low SVDs. A Newton corrector retracts proposed low steps onto stage9 plus
the normalization. A dense trust-region eigensolve includes negative
curvature. A small logarithmic barrier supplements hard feasibility checks
for the same strain, G, invariant-cross and K3 guards as newton.py.
The barrier multiplier is decreased with the current equation objective;
therefore this is an interior continuation heuristic, not a proof of global
convergence. The pure (no-barrier) gradient and Hessian are saved at the end.

The finite-difference audit in check_manifold.py uses corrected points and
projects the ambient low gradient difference onto the original tangent.
At epsilon1e-4 the relative Hessian discrepancy is1.3e-5. Smaller steps show
conditioning noise (about.02 at1e-5); no high-precision Hessian certification
is claimed. Stage9 constraints at the calibration points are ~3e-12.
