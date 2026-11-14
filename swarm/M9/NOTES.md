# M9 NOTES: class (b) in the chart (are M2's jets in R or Z; Z-constrained jets beyond the generic end)

STATUS (14 Nov, ~13:25; M9 finishing; summary for a successor; details R1-R8 below, write-up in result.md):
1. M2's non-symmetric chart jets are in Z, not R, from X-degree 9 on: rank M_6 = 162 with v = d_s(E,F) itself as the
   extra kernel vector (|M_6 v| ~ 1e-17 rel.). Mechanism: chart stage N enforces exactly M_{N-3} v = 0 (binding:
   Raychaudhuri rows). Stage-8 jets are in R. Seen on 4 branches (M2 s-gauge, L5 e-chart, new b1, b2) and at random
   points of Z_9. M8 confirmed on the exported jet in its Cartesian V(B) form.
   => generic (R) jets end at X-degree 9 (not 11, as the referee assumed); M2's degree-9/10 family is class (b).
2. P1's tower at the degree-10 jet: = seed A through M_5; one extra kernel vector (= v) at M_6 and M_7.
3. Stage 11 at M2's point redone: elimination rank 805 (M2's cut gave 802): 19 new conditions (not 22) on the 6-dim
   (8 free) family, residual .021 in the true cokernel, FD differential full rank and well conditioned, best linear
   step removes <= 29%. Independent branch b1 (stage 10 via branch_rho.py): same structure, linear step removes 1%.
   => class (b) jets exist for exactly two stages past the end of R-jets (X-degree 9, 10) and end at 11 on both
   branches tested (numerical, local).
Open: a global search of pi_6(Z_10) for stage-11 zeros; b2 at stage 10 (branch_rho.py); an exact (mod p) version of
the forcing statement; why the class-(b) tower closes exactly at level 8 (M_8) in P1's terms.

## Method (files)
- `m9lib.py`: `Alg` (dense float series in 3 variables, PAlg monomial order), `convert(Sc, y, nt)`:
  normalised label m_p/m = (D - C_p)/C, m(0)=1, psi = int m dp (so L_{m u} B^flat = 0, u_P1 = m u_os, P = 1/m,
  C_P1 = m C); transversal (p(psi), b=1, s=0); B-flow in chart space by Picard series; q = Phi_B^t + (0,0,m s);
  x = X(q); g_ij = x_i.x_j; E, F = adjugate entries, b = g_tt, w = g_pt, C = g_st, P = w_t - b_psi (restricted to
  their s-free / psi-only parts; the dropped parts are checked to start at degree >= 7-8).
  `build_matrix3`: float version of `swarm/P1/rigid_rank.build_matrix` for s-dependent backgrounds.
  `vhat`: Taylor coefficients of d_s(E,F) in P1's column order.  `scale_matrix(M, N, R)`: diagonal rescaling
  equivalent to x = R x' (rank unchanged; used R = 1, .5, .3, .2 to check gaps).
- `test_builder.py`: float builder vs P1's mod-p builder on random integer s-free jets, N=4: 0 mismatches of 4900.
- `load_check.py`: M2's files load in `make_chart(N, gauge='s', free=False, sfix=True)` (C0=.7, |u0|=1, es=1):
  |F| = 5.7e-10 (fh_fs10_N10), 1.6e-11 (pol_s9_N9), 4.1e-12 (ts_t8a_N8), 3e-13 (sym_N8/9, es=None).
- `analyse.py file N [nt=8] [Nm=6] [R=..]`: conversion checks, P1's six Ricci numerators by degree, singular values
  of M_Nm, |M v| by equation and row degree.  Accepts M2's `_mp.npy` (string) files.

## Results
R1 (validation). sym_N9, sym_N8 (M2's Killing-u s-gauge jets): det g = 1 to degree 7-8; b, w s-free and C psi-only to
  degree 8; P1's six Ricci numerators vanish (|coef| 1e-14 at degree 0 .. 1e-8 at degree 5, growth = coefficient size);
  |d_s(E,F)| = 3e-10 (symmetric); M_6 (231 x 168): 5 exact zeros (symbol kernel, 1e-21 rel.), then
  sigma_163/sigma_1 = 1.9e-9 (R=1), 4e-6 (R=.3): rank 163, in R (as L3 found for generic symmetric jets).
R2 (M2's jets are in Z from X-degree 9). Base point C0 = .7, E0 = .51, E_s(0) = 1 (non-symmetric at first order).
  | jet | sigma_162 / sigma_1 | sigma_163 / sigma_1 | |M v|/(|M||v|) | |v_0| |
  | ts_t8a_N8 (deg 8) | 1.5e-8 (R=1), 3.9e-7 (R=.3) | 1.1e-8, 3.0e-7 | 4e-5 (Raychaudhuri rows deg 5: 6e2) | 2.0 |
  | pol_s9_N9_mp (deg 9) | 8.6e-9 (R=1), 4.3e-8 (R=.2) | 3.9e-18, 2.2e-17 | 6e-18 .. 6e-17 | 2.2 |
  | fh_fs10_N10_mp (deg 10) | 8.3e-12 (R=1), 3.2e-10 (R=.2) | 1.4e-18, 1.0e-17 | 9e-19 .. 2e-17 | 3.3 |
  (float files give the same within a factor 2.)  So at X-degree 9 and 10: rank M_6 = 162 exactly (one extra kernel
  vector, = d_s(E,F)); at degree 8: rank 163 (R), and M_6 v = 0 fails only in the 21 top Raychaudhuri rows.
  Mechanism: the chart system at stage N gives the normal form to degree ~N-2 in adapted coordinates, hence P1's
  Phi = 0 to the degree that M_6 v = d_s Phi needs (2nd-order rows to degree 4, Raychaudhuri to 5) from N = 9 on.
  Consequence: every chart jet of X-degree >= 9 with d_s(E,F)(0) != 0 is in Z (a non-symmetric solution's jets are in
  Z, by Theorem A's own identity); "R-jets" exist only as truncations of degree <= 8.

R3 (structural). struct_check.py: 3 random points of Z_9 (low jet moved 0.05, full jet 0.4-0.6, re-solved to 2e-11):
  rank M_6 = 162, |M_6 v|/(|M||v|) 5e-17 .. 1e-16, at every point. Stage N of the chart enforces exactly M_{N-3} v = 0:
  stage 10: M_7 v = 0 (1.7e-17), M_8 v fails only in its top Raychaudhuri rows (1.4e3); stage 9: M_7 v fails there (5.8e2).
R4 (P1's kernel tower at the stage-10 jet, tower.py, nt = 10, R = .3): M_3..M_5 exactly as at seed A (ranks 27, 58, 105;
  ker projections [2,6,8,13], [2,6,7,7,12], [2,2,2,2,2,7]: the 2-dim v0-family); M_6: rank 162, ker 6, projection 1 at
  every K < 6 (= v); M_7: rank 234, ker 6, projection 1 (= v); M_8: rank 325, ker 5 = g_8 (v not yet extended: the
  top coefficients are free at stage 10).  Symmetric control sym_N9: M_6, M_7 rank 163, 235 (as seed A).
  Reading: class (b) at x0 = O_2 singular (rank M_6 = 162) with v in its kernel; each further level K needs v to extend
  to ker M_K (rank M_K = cols - 6), which the chart's stage K + 3 enforces; at stage 10 the 6 -> 7 extension holds.
  Rank increments at the Z-jet: 5->6: +57 = 51 + 6 (seed A: 51 + 7), 6->7: +72 = 67 + 5, 7->8: +91 = 85 + 6 (all of
  ker M_7 obstructed at the unadjusted jet; NOT evidence against squareness: the jet is not flat to the order M_8's
  syzygies need. It only shows v's extension to level 8 is not automatic before stage 11).

R5 (e-chart, independent branch; convert(..., uflow=True) adds the u-flow dq2/ds = m mu, needed when mu != 1; it
  reproduces the s-gauge numbers exactly). L5's own e-chart degree-8 jet pol_e8_N8 (L5 slice, a different branch from
  M2's s-gauge one): rank M_6 = 163 (sigma_163/sigma_1 = 1.4e-6 vs 1e-17 zeros), M v fails only in the top Raychaudhuri
  rows (2e4): in R.  M2's e-chart degree-9 jet pol_e9_N9 (free slice, C0 = .98) and the e-chart degree-8 image
  s2e_from_s9_N8 of the s-gauge degree-9 solution: rank 162, |M v|/(|M||v|) = 4e-16, 6e-16: in Z.  So the e-chart also
  forces Z from degree 9; and M2's homotopy from L5's R-jet pol_e8_N8 to e-chart degree 9 diverged (|w| -> inf), as
  Theorem A predicts for an R-jet (it can only reach stage 9 by moving its 8-jet into Z).

R6 (independent branch b1 from L5's N=4 start s1, branch.py; same fixed slice): N=5..9 by homotopy (|F| 2.5e-10 at
  N=9; the 3-jet had to move from .43 to 13 between N=8 and N=9). Stage 8: in R (sigma_163/sigma_1 = 4.7e-7 vs 1e-17,
  M v fails only in the top Raychaudhuri rows, 5e3). Stage 9: in Z (rank 162, sigma_163/sigma_1 = 1.7e-17,
  |M v|/(|M||v|) = 6e-17).  So the forcing at stage 9 holds on a second s-gauge branch.
  Stage 10 on b1: homotopy (rho = 1) failed at its first step (tau = 0, s_min 5e-8, coefficients up to 4e4): the
  absolute acceptance tolerance is below float64 reach at this scale; retry with branch_rho.py (rho = .3, relative
  tolerance) queued after b2.
R7 (independent branch b2 from L5's N=4 start s2): stage 8 in R (sigma_163/sigma_1 = 3.3e-7 vs 1e-17, M v fails only in
  the top Raychaudhuri rows, 1e4); stage 9 (|F| 5.6e-10, homotopy from |F(y0)| 1.1) in Z (rank 162, sigma_163/sigma_1
  2.6e-17, |M v|/(|M||v|) 7e-17).  Forcing at stage 9 now seen on four branches (M2 s-gauge, L5 e-chart, b1, b2).

R8 (stage 11 at M2's stage-10 point, f11_cond.py / f11_rankcut.py; runs/f11_cond_M2_*_gap.txt, f1[01]_rankcut_M2.txt):
  rank of the stage-11 elimination matrix = 805 (clean gap 3.2e-11 | 7e-17); M2's 1e-10 relative cut gave 802 ("68
  conditions, 22 new"): correct count 65 = 46 + 19 new. Stage 10 is clean (572, gap 4.2e-10 | 7e-17, 46 conditions).
  Residual 0.0215 (true cokernel). FD differential of the exact projected residual on T pi_6(Z_10): full rank,
  sv 1.3e-3..7.6e-4 (6-dim, fixed slice), 2.2e-3..7.5e-4 (8-dim, free); Kaufman Jacobian off by 100-150%.
  Best linear step removes 14% / 29% of |r| with |d| = 10.5 / 10.7: no zero nearby; overdetermined by 13 / 11.

R9 (branch b1 to stage 10 and 11): branch_rho.py (rho = .3, relative tolerance) took b1 from stage 9 to 10 in 27
  homotopy steps (|F| 9e-13 scaled, 1.3e-8 at rho = 1; s_min/s_max 1e-12) -> runs/brr_b1_N10.npy. Its 8-jet in Z, v in
  ker M_7 (1.9e-16). f11_cond: stage 10: 46 conditions, 6-dim pi_6(Z_10); stage 11: rank 805 (gap 2.1e-10 | 6e-17), 65
  conditions (19 new), |r| = 2.06, FD sv .27...17 (full rank), best linear step removes 1% (|d| 1.2). Same as R8.

## Dead ends
- Stage-11 LM in coordinates rescaled by rho = .3 (f11_multistart.py, free slice, from M2's degree-10 point):
  |F| 6.96e-7 -> 6.79e-7 in 60 steps, low jet moved 1e-3 (runs/f11_ms_rho0.3_s1.txt, stopped). As M2 found at rho = 1,
  LM floors on this ill-conditioned system say little; replaced by the condition analysis on T pi_6(Z_10) (f11_cond.py).

## Next steps
1. Write result.md section 1 (R1-R2) and post CLAIM; tell the orchestrator that the referee's M2 correction needs
   revising (M2's degree 9-10 jets are class (b) at x0; M2's end at 11 is about class (b)).
2. Degree 11 for class (b) = degree 11 for the chart (Z is automatic): strengthen or refute M2's obstruction.
   Ideas: (a) global search of the stage-11 residual over pi_6(Z_10) (6-8 dim) from many points; (b) other branches
   (es, C0, |u0|, L5's other degree-7 solutions); (c) interpret the 22 new stage-11 conditions via P1's structure
   (det O_2 = 0 along x, kernel direction, further orders) to see whether Z-propagation is what kills the family.
3. Check the degree at which Z is forced is structural: evaluate M_6 v at several stage-9 points (random points of
   Z_9 near pol_s9) and at an e-chart jet (pol_e9_N9 via s2e is the same branch).
