# High-precision polynomial chart

This is a numerical refinement tool with exact differentiation formulas.
Midpoint Newton iterates are NOT validated zeros. Arb residual enclosures
at the resulting dyadic points are rigorous arithmetic evaluations, subject
to the usual correctness of python-flint/Arb.

At a canonical first jet B0=e_z,u0=(a,0,1), fix the five constant entries
other than a. Stage9 has645 equations. Discard84 z-bracket coefficients
with positive z exponent by the exact divergence identity proved in X3's
certificate. The constant dot equation is identically satisfied by these
fixed entries. This leaves560 polynomial equations. Add ||Hess chi||^2-1=0.
The resulting561 constraints are quadratic.

Choose435 independent columns among high levels6..9 and126 low columns.
The remaining9 low entries are chart coordinates q; the remaining19 high
entries parametrize the constraint fiber. These choices are proposed by
floating QR once. All subsequent constraint correctors, derivatives and
fiber operations use120-digit Arb. A failed square solve rejects a chart
or trial. The corrector takes dyadic midpoints after each Newton step;
therefore success only means its residual is tiny, not that an interval
Newton existence theorem has been applied.

Add the186 level10 unknowns to the19 high constraint-fiber directions.
Choose185 active columns W from these205 directions. Minimize all235
level10 equations using the positive Gram matrix

    A=Df W, G=A^T A.

The residual is r=f at this fiber optimum. The script checks BOTH residual
orthogonality to all205 directions and the extent to which the185 selected
columns span their image. At the first evaluated point those defects are
below2e-116 and2e-104, respectively. No equation rows are dropped in the
level10 objective. Rank statements remain local numerical statements.

Lift derivatives of the9 linear free coordinates to a full tangent V by
solving the561 constraint equations, then adjust V along W so A^T Df V=0.
Since the free coordinates are linear, their second derivatives vanish.
Solve for the constraint multipliers on the561 dependent columns:

    Dc_dep^T lambda=(Df^T r)_dep.

With R=Hess(r.f-lambda.c), the exact chart Hessian is

    H=(Df V)^T(Df V)+V^T R V
      -(V^T R W) G^-1 (W^T R V).

Proof: differentiate c=0 twice; contraction with lambda gives the
constraint-curvature term, and there is no free-coordinate acceleration.
The second derivative of the least-squares objective is the resulting
Lagrangian quadratic form. High-high constraint and equation Hessians
vanish because all high variables have level>=6, and2*6>10+1. Thus its
high-high block is G. Minimizing over the derivative of the optimal high
fiber gives its Schur complement, the displayed last term. This also
accounts for the moving fiber image. All polynomial Hessians in the script
are assembled from the independent exact-rational coefficient list.

The initial evaluation restores stage9 plus normalization to3.64e-77 and
retains stage10 residual1.10354707e-8. It is therefore not a hidden stage9
error or a stage10 zero. The unconstrained9-coordinate Hessian has a negative
eigenvalue; it is not the8-dimensional fixed-K Hessian used earlier.

The optimizer uses the high-precision objective, gradient and Hessian, a
float64 eigensolve only for its9-dimensional trial step, and hard NumPy
checks of dimensionless G, invariant cross, and K3. The extra strain floor
is1e-8. Spatial normalization is an actual quadratic constraint. Every
candidate remains a finite jet; no toroidal topology or open-set solution
follows from a small residual.

Resource limitation: the first repeated-evaluation audit hit the default
3 GB address cap while loading JAX alongside Arb. JAX was removed entirely
from this path; guards need values only. The rerun also sets
MALLOC_ARENA_MAX=2, retaining the same3 GB cap and pinned cores.

The repeated-evaluation audit PASSED after that resource fix:
`runs/check_highprec_retry.txt`, with Hessian-vector relative error2.95e-4
at epsilon1e-6. The weakest directional curvature agrees to relative1.7e-5.
The optimizer's initial trust radius is now1e-5; a first .005 trial made the
undamped chart corrector diverge and was stopped without a new accepted point.
The quadratic is scaled before its float eigensolve to avoid an absolute
regularization floor tied to the magnitude of the residual.

A tangent predictor is available for subsequent runs. The derivative of the
optimal point, modulo the null fiber, is

    Vopt=V-W G^-1 W^T R V.

It follows by solving the high block of the differentiated stationarity
conditions in the same Schur calculation. Predict x+Vopt*dq before Newton
correction. This changes only the initial guess for the corrector; every
accepted point must still pass the120-digit constraint/fiber checks and
hard guards. The running hp_small process predates this predictor edit;
its artifact therefore records the original starting-guess method.

`X12_DPS=80` is available for continuation after comparison against120 digits;
initial hp_predict agreed with hp_small's120-digit residual to over60 digits.
The corrector tolerance is precision dependent (1e-50 at80, 1e-70 at120).
Newer evaluations reject any constraint/fiber span/orthogonality defect above
10^(-dps/2), and additionally test C*N for all stage9 fiber directions.
Endpoint reports include an outward LDL sign check on the9x9 Hessian and
||H^-1 g||_infinity when the solve succeeds. These are pointwise diagnostics,
not a stationary-point existence theorem.

`X12_EXPLICIT=1` selects the equivalent28-row objective from projection.py,
proved in compatibility.md. It removes new level10 variables from the fiber
optimization, leaving14 active directions among19. Saved artifacts reconstruct
the new level10 coefficients and check the full235 residual. check_projection.py
compares the complete objective, gradient and Hessian against the original
implementation at the same free coordinates. Consult NOTES.md for whether
that implementation audit has completed before relying on numerical output.

An optional follow-up comparison (`X12_STEP=gn`) can use the Gauss-Newton
trial model while still computing/reporting the exact Hessian. It is not
the default. With Vopt defined above, the exact residual derivative is
Dopt=Df*Vopt=D-A*G^-1*K^T (K=V^T R W), so its trial Hessian is Dopt^T Dopt.
This variant is intended only to test whether negative-curvature graph
steps are causing repeated costly rejections during nonstationary descent.
It cannot certify a minimum; the exact Hessian and all original feasibility
checks remain mandatory. At writing, no GN variant has been run.
