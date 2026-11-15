# Experimental physical Phi objective

This is a conditioning experiment using M19's proved compatibility identity
(`swarm/M19/theorem.md`, accepted in ORCH/referee_round3.md). It changes the
norm minimized by X11; values are not directly comparable with the old chart
norm. Its implemented values and derivatives require numerical checks.

On a regular chart, set

```
g_a = grad_x q_a,  d_i f = sum_a g_a[i] partial_a f,
B = beta X_b + nu X_s,  u = mu X_s,  F = B.B,
W = sum_ij (d_i B_j)^2 + D B.curl B + B.curl u,
Phi = sum_j (Lap u_j)(d_j F)
      + 2 sum_ij (d_i u_j)(d_i d_j F) + 2 u.grad W.
```

These are the manifest formula in M19, evaluated directly in chart
coordinates. The identity `u=mu X_s` also holds off the constraint set:
the chart definitions give `B.u=C` and `B cross u=grad p`, hence
`u=(CB+grad p cross B)/F`. This is useful when differentiating the constrained
objective. The implementation computes through degree 9, enough for Phi_7;
derivatives of X are formed first from the stage-11 chart.

On Z_10 on the generic regular C0!=0 chart stratum used here, all lower
homogeneous parts Phi_0,...,Phi_6 vanish. Consequently
conversion of the leading Phi_7 to Cartesian coordinates only uses the
inverse first Jacobian. The implementation uses that linear substitution as
an off-manifold extension. On the constraint manifold it agrees with the
actual Cartesian coefficient. Multipliers are differentiated with this same
extension; omitting their curvature would not give the constrained Hessian.
No assertion of chart-to-Cartesian rank equivalence at C0=0 is made here.

Let c_alpha be the degree-7 coefficients of Phi in q/rho. Associate the
symmetric tensor T with entries T_(i1...i7)=c_alpha alpha!/7!, where alpha
counts the occurrences of 0,1,2. Transform each index by
P=(dX/dq)^(-1)/(rho |u0|), and divide T by |u0|^4. The 36 independent entries,
multiplied by sqrt(7!/alpha!), have Euclidean norm equal to the full tensor's
Frobenius norm. This norm is rotation invariant. Physical dilation x'=kx,
u'=u/k gives Phi'=Phi/k^4 and the degree-7 coefficients scale k^-11, so
division by |u0|^11 is similarity invariant. This defines a positive norm,
not the unweighted monomial norm in M19/cfiber.py or X11's old chart norm.

High-fiber affinity: assign weight k-1 to an X coefficient of degree k and
weight m to a profile coefficient of degree m. Each coefficient of degree m
of X_q, B, u, or the reciprocal frame has weight at most m; inverses have
the same property since their degree-zero denominators have weight zero.
A physical derivative raises the weight bound by one. Thus a degree-m
coefficient of Phi has weight at most m+3. At m=7 this is 10, while two
variables of chart level >=7 have total weight >=12. The expression is
therefore affine in those high variables. It is independent of level 11:
the manifest formula only requires B and u through degree 9, hence X
through degree 10 and profiles through degree 9. The first-jet norm and
coordinate transformations do not change these statements.

The proposed blocks keep the original stage-10 constraints (ranks 197/572,
8-dimensional base) and replace stage-11 residuals by the 36 Phi rows. On
the generic stratum their high-fiber image should have rank 17; this is
checked numerically, never inferred merely from a hardcoded rank. The
existing exact-Hessian variable-projection code handles this smaller rank.

## Checks and limits

`runs/phi_D_audit.json` compares the direct JAX chart expression to an
independent NumPy Cartesian conversion at a fixed dilation k=4. The physical
tensor norm is 13.16708599 at the same full representative, with relative
vector difference 1.17e-9. The affine second difference is 2.84e-15 relative
to the high-direction response; level-11 dependence is exactly zero in the
numerical test. Lower chart Phi coefficients are at most 9.16e-13.
These are numerical CLAIMs, not interval or high-precision certificates.

`runs/cart_D_rank.json` separately audits M19's unweighted Cartesian norm.
Column and row/column equilibration both recover generic ranks 676 and 17,
with stage-10 errors about 4e-14 and projected physical unit-u Phi norm
0.42453098 (different metric). They agree within 1e-8 relative. Without
equilibration, retaining rank 676 gives a roughly 2.3e-4 relative discrepancy;
the automatic threshold incorrectly drops the last nonzero singular value.
This is evidence for numerical scaling sensitivity, not an exact rank proof.

`runs/phi_D_check.txt` eliminates the new fiber at the same low jet, giving
tensor residual .04435381063 and rank-17 gap5.629 decades. Its exact-AD Hessian
extremes are -.0685582 and .3201203. Retracted gradient differences at h=.001
give -.0675767 and .3200913 (full HVP errors2.09% and .295%). At h=.00025
the errors worsen to8.34% and3.44%; constraint/fiber cancellation limits the
float audit. The signs of these two directions are supported, but the test
does not establish many digits or certify weak eigenvalues. Gradient divided
by half the squared residual is18.17, so the point is not stationary.

## Optional column equilibration

`scaled_structure.py` changes high-variable coordinates without changing
the residual norm. If M D=U_1 S V_1^T is the nonzero part of the column-scaled
stage10 matrix, use P=D V_1 S^-1 U_1^T as its generalized inverse and
N=D V_0 as its null basis. Then MP=U_1 U_1^T, MN=0; the left compatibility
conditions and feasible base are unchanged. In particular, the derivative
lift -P J_low is valid. The constraint multiplier solve also remains valid:
if G_high=M^T lambda, then P^T G_high is the component of lambda in range M.
The remaining multiplier components are solved through the unchanged left
compatibility conditions as before.

Likewise, if A_f D_f=U_f S_f V_f^T, the stored right inverse is
D_f V_f S_f^-1, which obeys A_f D_f V_f S_f^-1=U_f. This gives the whitened
fiber lifts used by X5's Hessian. These identities prove algebraic invariance
of the projection at fixed low jet, assuming the same exact ranks. Floating
point rank gaps can change, so scaled and unscaled values/derivatives must
be compared numerically. Reported numerical conditioning is explicitly marked
as column-equilibrated when this option is used.

At the same original D low jet, the scaled check gives .04435394656 versus
the unscaled .04435381063 (3.1e-6 relative). Stage10 error is1.57e-13;
the M10 gap increases6.00->7.83 decades, but the fiber gap changes5.63->5.49.
Extremal AD Hessian values are -.06855808/.32010657. Negative-direction HVP
errors at h=.001/.00025 are .545%/1.535%; positive errors .296%/2.416%.
Thus scaling is helpful but does not supply a precision certificate or remove
the compatibility fiber's conditioning issue. See phi_D_scaled_check.txt.

The later scaled endpoint test is more favorable than the earlier comparison:
from `phi_descent_D` it accepts three steps, .0133438973 -> .0113490225,
with constraint6.97e-13 and fiber gap4.498 decades. Thus the unscaled
endpoint's4.0635 gap is not an obstruction to this numerical variant.
The scaled continuation is pursued separately; no arbitrary cutoff failure
or positive floor is inferred from the earlier checkpoint. The separate
ledger and plot are generated by `summarize_phi.py`.

The optional internal row variant takes R M D=U S V^T with diagonal positive
R. Use P=D V_1 S^-1 U_1^T R and N=D V_0. Then MP is a projection onto
range M, MN=0, and R U_0 spans ker(M^T). Storing R U_1 and R U_0 in the
original formulas gives both the original-row correction and multiplier
solves; the residual function differentiated by AD is unchanged. Indeed
P^T G_high is a particular multiplier whenever G_high is in range M^T,
and the remaining multiplier is expanded in R U_0. This proves algebraic
equivalence at exact constant rank. Numerical errors and row-scaled singular
ratios still require separate audits. The CLI flag is --equilibrate-rows.

## Orthonormal high-nullspace control

The optional `--orthonormal-null` computes a thin QR factorization N=Q R
after the scaled stage10 decomposition, and stores Q in place of N. At
constant rank N has full column rank, so R is invertible and ker M is
unchanged. Every high direction N a equals Q(R a); conversely Q b=N(R^-1 b).
Thus [J_new,H N,T11] and [J_new,H Q,T11] have identical images. Their
orthogonal residual projectors, minimized scalar values, and derivatives
in the same low coordinates agree in exact arithmetic. The constraint
particular lift and multiplier solve are unchanged; the affine-fiber
inverse is recomputed in the new coordinates. This is a basis-conditioning
test, not a changed norm or weakened physical guard. Numerical comparisons
remain necessary before adopting it for continuation.

The Phi endpoint test rejects this variant numerically: fiber gap falls
4.060->1.837 decades (below the guard4), while M10 null error rises from
5.9e-15 to3.65e-12. The residual agrees within8.0e-7 relative, but the
Hessian changes and the first weak HVP control has relative error304.
Exact image invariance therefore does not justify using this floating point
basis. No accepted descent trajectory uses the QR variant.

## Basis-invariant scaling within the high null block

Per-column equilibration of J_new,H N depends on the arbitrary orthogonal
basis returned for the nullspace of the scaled M10 matrix. At fixed low
jet, N and N O are equally valid for any orthogonal O. Before subsequent
per-column scaling, [J_new,H N O,T11]=[J_new,H N,T11] diag(O,I), so their
singular values agree. Different individual column lengths can destroy
that invariance after diagonal equilibration, although the exact objective
image and least-squares value still agree.

For example, A=diag(1,2) becomes the identity after individual column
normalization. After a45-degree right rotation, both column lengths are
sqrt(5/2); their normalization leaves singular-value ratio2, instead of1.
Thus this dependence is already present in exact arithmetic, before the
additional floating point noise in nominally zero singular values.

Optional `--fiber-block-scale` uses one common scale on the N block:
sqrt(n)/||J_new,H N||_F, with a numerical floor for a zero block. The
Frobenius norm is invariant under O. Consequently the scaled fiber matrices
are again related by diag(O,I), and their singular values agree in exact
arithmetic. The fixed-coordinate T11 columns retain their individual scales.
This preserves the weighted M10 null basis (unlike the rejected QR test),
the original residual norm, and all physical guards. It removes this one
arbitrary basis dependence, not every source of numerical rank uncertainty.
Value, gap and derivative checks are still required before adoption.

The fixed D endpoint control (`runs/D_blockscale_check.json`) is complete.
Its chart residual3.98548590e-9 differs by4.5e-6 relative from the ordinary
column-scaled value, and the fiber gap4.02158 is essentially unchanged.
Weak HVP relative errors are.991/1.284; strong errors.135/.616. Scalar
energy curvatures have the AD signs, but magnitudes differ8--18%. Thus the
exact basis-invariance improvement does not cure this numerical bottleneck.
No accepted continuation uses block scaling.
