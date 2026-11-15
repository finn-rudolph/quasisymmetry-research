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
