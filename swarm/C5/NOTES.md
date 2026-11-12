# C5 NOTES (ansatz brute force)

Status (11-12): step 1 done (negative). Working on step 2 (finite-Fourier Lagrangian maps + QS).

## Done
- R1. `t1_nostell.py`: both families of arXiv:2610.07304 (refs/equilibria_without_stellarator_symmetry.tex)
  are exact (div, force <= 7e-15) but NOT quasisymmetric: two-term residual 0.02..1.0 (scales with eps),
  current residual 1e-3..0.1, on 2 surfaces x 6 parameter sets each (tau0, tau1 != 0 included).
  Evidence: numerical (float64 AD), residuals O(eps) not small.

## Dead ends
- Families of 2610.07304: not QS (see R1).

## Next
- Step 2: general solver for maps x = sum_k X_k(a,b) e^{ik zeta}.
