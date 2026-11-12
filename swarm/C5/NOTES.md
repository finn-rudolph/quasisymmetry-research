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

## Formulation used for step 2 (doubly periodic QS system; validated)
Map x(r,s,c), 2pi-periodic in s (symmetry angle, u ~ x_s) and c; B = omega(r) bh, bh = x_c + tau(r) x_s.
QS + MHS (irrational or rational tau alike) is equivalent to:
 (1) det[x_r,x_s,x_c] = 1 (flux label r chosen so)   (2) |bh|^2 = beta(r,c)   (3) x_s.bh = chat(r)
 (4) W = x_r.bh has no s-dependence and d_c W = d_r beta + lam beta + const(r), lam = omega'/omega.
Derivation: covariant force balance D_t(B_i) - d_i B^2 = d_i p with D_t = d_c + tau d_s; u = k(r) d_s.
p' is fixed by the (0,0) mode of (4). Killing <=> x_s = k (alpha + beta x X).
`dp_solver.py`: finite Fourier modes in (s,c), Taylor degree n in r, residual + Jacobian in JAX, LM.
`dp_test_exact.py`: axisymmetric iota=2 Solov'ev (x+iy = e^{is}(cos b + sin b e^{ic}), z = sin 2b sin c /2,
tau=-1/2) satisfies the system to 2e-12 at n=4 (validates signs).
