# Exact Hessian and guarded search conventions

## Lemma: Hessian of the affine least-squares envelope

Let F(x,y)=b(x)+A(x)y be C2, with A of constant rank on an open set of x.
Let y*=-A^+b, r=F(x,y*), and phi(x)=|r|^2/2. All row weights are fixed.
Let J=partial_x F evaluated at (x,y*) and R=Hess_(x,y)(r.F), with r held
fixed during this differentiation. Suppose F is affine in y, so R_yy=0.
For the thin active SVD A=U S V^T put P=I-U U^T and M=S^-1 V^T R_yx.
Then

    grad phi=J^T r,
    Hess phi=(P J)^T(P J)+R_xx
             -(U^T J)^T M-M^T(U^T J)-M^T M.

Proof. A^T r=0 makes the first derivative independent of dy*. Differentiate
that stationarity equation in a direction h:

    A^T A dy* = -(A^T J+R_yx)h.

Every kernel vector n of A has r^T(dA)n=0: differentiate a local smooth
kernel section A n=0 and use r^T A=0. Hence the right side is in range A^T;
any derivative of y* in ker A has no effect on the following expression.
Differentiating J^T r gives

    Hess phi = J^T J+R_xx
       -(J^T A+R_xy)(A^T A)^+(A^T J+R_yx).

Insert the active SVD, expand the square, and cancel J^T U U^T J.
This yields the stated formula. Constant rank guarantees smooth A^+ and
local kernel sections. This proof also covers redundant equation rows.
The expression is a Schur complement, NOT merely the Gauss-Newton matrix
of a projected residual. QED.

Application: X3's quadratic vacuum system, high levels >=6 at stages9/10.
R is the exactly assembled contracted Hessian of that quadratic system.
A fixed linear map fixes B0, fixes the residual rotation of u_perp, imposes
u0.B0=1, and retains the physical u_perp amplitude as a free coordinate.
All other levels<=5 are free. Spatial scaling is fixed by ||Hess chi||=1.
The implementation uses every equation and no numerical syzygy removal.
The formula is exact mathematically; SVD rank selection and all optimizer
arithmetic are float64 and are NOT validated existence/positivity evidence.

## Guards and optimizer

`newton.py` uses scipy trust-constr, exact objective gradient/Hessian and
JAX float64 derivatives through second order of five low-jet quantities.
The equality is ||Hess chi||^2=1. Four hard inequalities bound strain norm,
signed G, |grad F cross grad G|, and K3 = sigma_min/sigma_max of the six
Euclidean Killing columns through magnetic degree3. The latter uses chi
through degree5, hence depends only on the uneliminated variables.
Its equivalent smooth inequality is lambda_min(K^T K)-k0^2 lambda_max>=0;
this is C2 when the extreme eigenvalues are simple, as monitored by checks.
The lower thresholds are explicit fractions of the starting diagnostics.
`keep_feasible=True` enforces these inequalities at accepted evaluations;
actual constraint residuals are saved and reported. The equality can have
small nonzero error at intermediate iterates. All normalized metrics are
therefore interpreted at feasible endpoints; an unfinished run is not a
stationary minimum. Trust-region CG can use negative curvature (its stop
code is saved). No penalty is used as an inequality certificate.

The fixed apolar equation norm determines the objective; rowpower optionally
changes weights by a fixed factor rowpower^(equation level-1). This changes
numerical minima, never zeros. No normalization by a moving high-degree
forcing is used. X3 source coefficients and the accepted certificate are
read-only. All generated coefficients are serialized as JSON in X12/runs.

`check.py` compares the exact Hessian against finite differences of the
independently evaluated envelope gradient, guard Hessians against derivative
differences, and K3 against X7's audit. At the certificate-derived stage10
point: best relative Hessian error7.7e-9; guard error2.4e-10; K3 agrees to
roundoff. High-block rank620, smallest retained/largest singular ratio9.3e-8.
These checks validate implementation numerically, not the field equations.
