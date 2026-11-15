# Separable S5 search step

The order4 variables enter affinely, as proved in `order4_affinity.md`.
At a current point write the scaled Jacobian as [L,Y], with Y the affine
columns. Select independent columns of Y. Let Z=(Y^T Y)^-1 Y^T and
P=I-YZ. For a desired linear correction rhs, first minimize

    ||P L delta_lower - P rhs||,

then among its minimizers minimize ||delta_lower||. The affine correction
is Z(rhs-L delta_lower). This gives a least-squares full Newton correction
without penalizing its affine coordinates. Trial points subsequently refit
the entire affine block against the same fixed residual weights.

For a rank factorization B=P L=U V with U full column rank and V full row
rank, the formula used is

    w=(U^T U)^-1 U^T P rhs,
    delta_lower=V^T(V V^T)^-1 w.

These are the ordinary orthogonal projection/minimum-norm identities.
Independent pivot rows and columns give V=H^-1 B_selected_rows, where H
is their square intersection. Rank decisions and all step calculations
are numerical; this is not an existence or incompatibility certificate.
The complete residual and final independent Decimal check remain mandatory.

## Derivative of the refitted residual

The displayed step solves the full linearized equations before the affine
trial is refitted. It is not claimed to be the exact Jacobian of the
nonlinear variable-projection residual away from a zero. For fixed row
weights, write the weighted residual as r(l,y)=b(l)+Y(l)y, assume Y has
full column rank, and put y=y*(l), its least-squares minimizer. With
Z=(Y^T Y)^-1 Y^T, P=I-YZ and L=partial_l r at fixed y, differentiation of
Y^T r=0 gives

    D r_projected[dl] = P L dl - Z^T (D Y[dl])^T r.

Indeed, differentiating the normal equation yields
Y^T(L dl+Y dy)+(DY[dl])^T r=0; solving for dy gives the formula. The
second term is in the column space of Y and is orthogonal to r. It
therefore does not alter the first derivative of the squared residual
norm, but it can affect Gauss-Newton curvature and step acceptance. It
vanishes at an exact zero. The implemented trial refit and line search
evaluate the actual residual, so no descent or convergence theorem is
assumed from dropping this term.

The mixed derivatives of Y can be obtained from differences of lower-data
Jacobians at shifted affine coordinates: joint affinity makes that
difference exact in the affine displacement. The separate experiment in
`projected_jacobian.py` implements this formula; `projected_problem.py`
connects it to the physical S5 map, and `solve_projected.py` provides a
search using the full projected derivative. Each derivative costs one
additional lower-data Jacobian per effective affine coordinate.

`check_projected_formula.py` passed a nonzero-residual nonlinear example:
the complete projected derivative agrees with centered differences to
5.5e-79, and the least-squares step satisfies its normal equations below
1e-120. The subsequent `check_projected_tower.py` PASSED at the physical
S5 K16 map after affine refitting: all three centered directional errors
were below4e-62 at140-digit arithmetic, while the residual-dependent
Jacobian correction had maximum magnitude2.405e-4. The projected residual
was orthogonal to the affine columns to6.5e-142. This is a numerical
derivative validation, not a zero or existence certificate. Files:
`runs/check_projected_tower.json/.txt`. A bounded physical search with the
new solver is now in progress; no result is claimed yet.
