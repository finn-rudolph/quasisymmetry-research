# M2 NOTES: the chart (p, b = B^2, e = |grad p|^2) at X-degree 8 and 9

STATUS (14 Nov, start): reading done; plan below. No results yet.

## Plan (refined after reading L5)
Key structural fact used: the chart system at stage N is AFFINE in all coefficients of level > K0 (level = X-degree,
beta/C/D degree + 1) as long as N <= 2 K0 (products of two such coefficients land at level >= 2 K0 + 1).
So "does a K0-jet extend to a stage-N solution" is an exact LINEAR problem M(y_low) w = h(y_low):
 - N = 8 with K0 = 4, N = 9 with K0 = 5 (or K0 = 4 with mild quadratic terms).
 - compatibility conditions = left kernel of M applied to h: polynomial conditions on the low jet only.
 - search = variable projection (VarPro) over the low jet (~115 unknowns) instead of LM over 539.
 - certification: final point refined in mpmath (40 digits), Jacobian of full row rank (Kantorovich).
Also: L5's slice C0 = 0.7, |X_e(0)| = 1 fixes TWO invariants (scalings only fix b0 = e0 = 1); free them.
Also: identify the third-order hidden condition chi (cokernel of the rho-augmented symbol, family C(N-2,2)).

## Done

## Dead ends

## Next steps
