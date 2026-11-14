# M2 NOTES: the chart (p, b = B^2, e = |grad p|^2) at X-degree 8 and 9

STATUS (14 Nov, ~10:45): L5's chart (e-chart, slice C0=0.7, |X_e(0)|=1) N=8 SOLVED and checked to 46 digits;
s-gauge N=8, N=9 solved (float64, regular). Counts predict death at s-gauge degree 11. e-chart N=9 homotopy running.

## Method (files)
- m2lib.py: Elim (split of the stage-N system at level K0; level = X-degree, beta/C/D degree + 1; equations
  R1/R2/mu at degree d -> level d+1, R3 at degree d -> level d+2). For N <= 2 K0 the stage-N equations are AFFINE
  in the unknowns of level > K0 (checked: defect 1e-13), so extension of a K0-jet is a linear problem
  M(yL) w + h(yL) = 0; conditions on the K0-jet = left kernel of M applied to h, minus the closure identities
  (count nid = sum_{k=K0-2}^{N-3} #monomials of degree k).  stage_conditions(): counts + Jacobian of the conditions
  on T Z_K0.  sfix_chart(): s-gauge with the residual gauge s -> s + g(p,b) fixed by X_z(p,b,0) = 0;
  s_gauge_fix() transforms a solution into it.  tsvd_newton / manifold_newton: Newton for the genuine conditions
  on Z_K0 with the step restricted to the genuine count of singular directions (the Kaufman Jacobian has spurious
  O(|r_H|) directions from the identity part of the cokernel; plain LM/VarPro follows them to infinity).
- test1.py, condjac.py, newcond.py, stagecount.py (counts), varpro.py (LM over the low jet; drifts, see dead ends),
  tsvd_run.py (projected Gauss-Newton), hom_run.py (homotopy F_H = (1-tau) F_H(y0), adaptive), polish.py,
  gfix_test.py.

## Results
R1 (counts, e-chart, L5 slice C0=0.7, |X_e(0)|=1, at L5's N=7 solution): conditions on the 4-jet (dim T Z_4 = 49)
  from stage N = 5,6,7,8: 14, 18, 22, 24 (Jacobian rank = count for N <= 7). Reproduces L5's d(4) = 35, 31, 27.
  The two new conditions at N=8 have small differentials on T pi_4(Z_7) (4e-3, 3e-3) against a residual 1.4e-3.
R2 (s-gauge N=8 EXISTS; numerical, float64): from L5's gs1.0 N=7 solution (e_s(0)=1, C0=0.7, |u0|=1), gauge-fixed,
  projected Gauss-Newton on the 4-jet converges quadratically in 6 steps: |F_full| = 4e-12 (float floor), 4-jet
  moved by ~0.1, 4-jet coefficients O(1) (2.3, .93, .41, .35 by degree) but levels 5-8 large (14, 24, 25, 39:
  min-norm solution of an ill-conditioned M, s_min 1.9e-5). File ts_t8a_N8.npy (sfix layout). Earlier VarPro
  solution pol_gs1_N8.npy / gf_gs1_N8.npy (rank 437 = net + 1, s_min 5.5e-5, |F| 6e-12, huge coefficients).
  L5's "s-gauge e_s(0)=1 stalls at N=8" was a solver failure.
R3 (counts, s-gauge sfix, es=1, C0=.7, at the N=8 solutions): conditions on the K0-jet from stage N
  K0=4 (dimT 34): N=5..8: 6, 9, 9, 10
  K0=5 (dimT 44): N=6..10: 10, 16, 19, 26, 38
  K0=6 (dimT 52): N=7..12: 15, 25, 33, 46, 65, 92
  K0=7 (dimT 57): N=9..13: 36, 50, 70, 97, 133
  => expected dim pi_K(Z_N) (K>=5): N=8: ~25, N=9: 18-21, N=10: 6-7, N=11: -13 (K=6 and K=7 agree).
  Jacobian rank of the conditions = count wherever evaluated at a solution (N <= 8); N >= 9 counts are at
  non-solution points (generic rank of M; at solutions the rank of M can only drop -> more conditions).
  CLAIM (counting, heuristic): first-order non-symmetric jets (e_s(0) != 0) cannot exist at s-gauge degree 11
  unless 13+ conditions become dependent on the solution set (as they do on the symmetric locus).

R4 (e-chart N=8 EXISTS; numerical + mpmath): homotopy F_H(y) = (1-tau) F_H(y0) from L5's chain_s4_N7.npy with the
  manifold-Newton corrector reaches tau=1 in 20 s (hom_he8.txt); polished: |F| 1e-11, Jacobian rank 436 = net,
  s_min 1.7e-5 (pol_e8_N8.npy). mpcheck.py (residual in mpmath, steps from the float64 pseudo-inverse):
  |F| 8e-12 -> 8e-20 -> 4e-30 -> 5e-40 -> 1e-46 at 50 digits, total displacement 6.1e-10: an exact solution of the
  truncated N=8 system lies within 6e-10 of the float point. C0=.7, mu0=u.grad e=1.22 (non-symmetric at first
  order). The 4-jet barely moves (|yL| 8.168 -> 8.202); levels 5-8 are large (54-100). L5's N=8 'stall' = solver.
R5 (s-gauge N=9 EXISTS; float64): homotopy from ts_t8a_N8 (adaptive, 261 s, hom_run.py), polished |F| 1.6e-11,
  rank 607 = net + 1, s_min 5.5e-6, Newton step 1e-9 (pol_s9_N9.npy). 4-jet coefficients O(1), levels >= 5 up to
  220. Not yet checked in mpmath (s_min^2 ~ |F|: needs it).

R6 (the third-order hidden condition chi: principal part identified; numerical, exact up to float rank decisions):
  in the system augmented by the Raychaudhuri equation rho (extra 'ray'), the new part of the top-block cokernel
  at stage N restricted to the rho rows (degree N-2) has dimension C(N-2,2) and equals EXACTLY the span of the
  functionals f -> (Q(d) d^beta f)(0), |beta| = N-4 (principal cosines 1.000000 at N = 5, 6, 7, s-gauge sfix),
  with Q(xi) = (xi.u)(xi.B) (symmetrised; eigenvalues (C +- |u||B|)/2 and 0 on grad p: matched to 1e-15 at two
  base points, s-gauge C0=.7,|u|=1 -> ratio -3/17; e-chart |u|=1.2207 -> ratio -0.2711). So
     chi = (u.grad)(B.grad) rho + (terms of order <= 3 in X, from derivatives of R1-R3),
  i.e. the top-order free data of the chart system reach rho only through polynomials f with
  (u.grad)(B.grad) f = 0 (a function constant along u plus one constant along B; 2k+1 per degree k), and the
  hidden third-order condition is the obstruction for the rest. Characteristic covectors: xi.u = 0 or xi.B = 0.
  chiQ.py. In the e-chart there is one more cokernel element at N=5 (R2 algebraic gauge); s-gauge is clean.

## Dead ends
- VarPro with LM (scipy trf) on the low jet: drifts to |yL| ~ 1e4 (e-chart) or to huge coefficients (s-gauge),
  following spurious O(|r_H|) directions of the Kaufman Jacobian. Use tsvd/manifold Newton instead.
- Projected GN directly at e-chart N=8 and s-gauge N=9: Newton steps 0.3-5, backtracking stalls (far start).

## Next steps
1. s-gauge N=9 by homotopy (running: h9b; tau reached 0.92, fails near 1: |w| grows linearly).
2. Counts with C0, |u0| free (2 more dims) and at other branches; exact (mod p) rank of M at rational jets.
3. e-chart N=8 = s-gauge N=9 (coordinate change e(p,b,s)); transform once s-gauge N=9 exists.
4. (done, R6) principal part of chi. Open: closed form of its lower-order terms; next hidden conditions.
