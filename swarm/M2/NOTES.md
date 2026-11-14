# M2 NOTES: the chart (p, b = B^2, e = |grad p|^2) at X-degree 8 and 9

STATUS (14 Nov 10:30, M2 finished; summary for a successor):
1. L5's degree-8 stall was the solver. Non-symmetric QS chart jets with C != 0 EXIST at X-degree 8 (L5's own slice)
   and 9 in L5's e-chart, and at 8, 9, 10 in the s-gauge; each verified by mpmath iterative refinement (R4, R7, R9,
   R13; table in result.md). Exact elimination (stage N affine in levels > N/2) turns extension into linear algebra.
2. Counts of conditions (both charts, verified independent at solutions through degree 10): expected dimension of
   the deep-jet projections ~26-33, 19, 6, -13 at degree 8, 9, 10, 11. At the degree-10 solution: 22 new degree-11
   conditions on a 6-manifold, full-rank differential, residual .033; LM (150 steps, C0 and |u0| free) only lowers it
   to 1.2e-2 and levels off (R15). Symmetric calibration: there the same conditions vanish, degenerate (R14).
   CLAIM (heuristic): class (b) jets die at s-gauge degree 11 (e-chart 10); not a proof.
3. The third-order hidden condition: chi = (u.grad)(B.grad) rho + lower order (R6), principal part exact.
Next steps for a successor: certify the degree-11 obstruction (global min over the 6-8-dim family pi_6(Z_10), or an
algebraic argument from the cascade); closed form of chi and of the next hidden conditions; det O_2 (P1 R25) at
the degree-10 jet.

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

R7 (s-gauge N=9 checked in mpmath): |F| 2e-11 -> 1e-19 -> 2e-28 -> 5e-37 -> 9e-46 (50 digits), displacement 1e-9.
R8 (s2e.py, coordinate change (p,b,s) -> (p,b,e)): s-gauge degree N with e_s(0) != 0 -> e-chart degree N-1. Applied
  to pol_s9_N9: e-chart N=8 jet with |F| = 6.5e-12 (C0' = .98, |X_e(0)| = .364, mu0 = 3.84, beta0 = .89). Independent
  check of both codes and of the stage shift.

R9 (e-chart N=9 EXISTS; numerical + mpmath): the e-chart image of the s-gauge N=9 solution (s2e, free slice
  C0 = .98, |X_e(0)| = .364, mu0 = 3.84, beta0 = .89) already satisfies the e-chart stage-9 conditions on its 5-jet
  (|r_H| 4.9e-11, gap 1.1e-6 | 5e-12); high levels by least squares (extend_lsq.py) -> |F| 2.5e-11 (pol_e9_N9.npy,
  free layout). Jacobian rank 606 = net (gap 3.3e-8 | 5.5e-12; ill-conditioned). mpmath with rank 606: |F| 1.9e-11
  -> 1e-16 -> 3e-23 -> 8e-30 -> 2e-36 -> 5e-43, displacement 4.3e-8. (With rank 602 the refinement stalls at 5e-15.)
R10 (counts, e-chart, L5 slice, at pol_e8_N8): K0=5 (dimT 65): N=6..10: 23, 31, 39, 46, 59; K0=6 (dimT 80): N=7..11:
  34, 47, 60, 73, 93 -> expected dims N=8: 26-33, N=9: 19-20, N=10: 6-7, N=11: -13 (same as the s-gauge).
R11 (N=10 is far): at the s-gauge N=9 point the 12 new N=10 conditions on T pi_5(Z_9) (dim 18) have residual 0.07 and
  singular values 2.5e-2 .. 2e-3 (12th), then a spurious tail; Newton step ~36. Homotopies at N=10 failed in the
  corrector (|r_H| stalls at 1e-4..1e-6 even for tau = 0.02).

R12 (better solver): Elim(noid=True) / closure_drop() drop the R3pb rows at monomials with third exponent >= 1,
  which the closure identity makes redundant (count C(N,3) = #identities): the reduced system has no syzygies
  (rank = #equations, e.g. 816/816 at s-gauge N=10). fullhom.py = homotopy F(y) = (1-tau) F(y0) on the reduced system
  with exact Jacobian and min-norm Gauss-Newton corrector: robust where hom_run (VarPro + Kaufman Jacobian) failed.
  The Kaufman Jacobian is unreliable when |r_H| is not << s_min(M) (M ill-conditioned, s_min 1e-5..1e-7).

R13 (s-gauge N=10 EXISTS; numerical + mpmath): fullhom.py 10 from pol_s9_N9 (lsq0=5) reaches tau=1 in 580 s
  (fh_fs10.txt): |F| 5.7e-10, rank 816/816 (identity-free), s_min 2.5e-9 (very ill-conditioned), coefficients
  4.4, 2.6, 3.1, 9.5, 20, 48, 110, 310, 880, 520 by degree (fh_fs10_N10.npy). mpmath (60 digits, rank 816):
  |F| 4.8e-10 -> 1.3e-12 -> 1.6e-14 -> 6.5e-16 -> 3.8e-17 -> 1.5e-18 -> 8.8e-20 -> 3.3e-21, steps decreasing by ~0.05
  per iteration, total displacement 1.3e-5: an exact solution of the truncated N=10 system lies within ~1.3e-5.
  Its e-chart image (s2e) is an e-chart N=9 jet (|F| 2.3e-10) whose 5-jet does NOT satisfy the e-chart N=10
  conditions (|r_H| 3.8e-3; count 62 there).
  At this point: N=10 conditions on the 6-jet = 46, independent (gap 3.1e-7 | 1.3e-11) -> pi_6(Z_10) is a 6-dim
  manifold here (= expected dim). N=11: 68 conditions (rank M lower than at the N=8 point: 68 vs 65), i.e. 22 NEW
  ones on the 6-dim T pi_6(Z_10), differential of full rank 6 (sv 1.9e-3 .. 8.9e-5), residual 0.033.
R14 (calibration on the symmetric locus): symcal.py builds s-gauge jets with d_s G_ij = 0 (Killing u) by LM, N=7,8,9
  (|F| 3e-13, max|e_s| 3e-14; N=10 out of memory in jacfwd). At sym_N9: the N=9 conditions on the 6-jet (count 35)
  are DEPENDENT (singular values ~1e-13 already below the count); N=10 (count 51) and N=11 (count 74) conditions
  vanish (|r_H| 1e-12, 3e-12) with differentials ~1e-12 on T pi(Z_9): massive degeneracy, as it must be. At the
  non-symmetric points the same conditions are independent (clean gaps) through N=10, and at N=11 not satisfiable
  near the N=10 point (R13). The counting method detects the special locus where it exists.

R15 (degree 11, LM floor, s-gauge fixed slice; lm_floor.py, lmf_f11.txt): identity-free stage-11 system (1068 eqs,
  1095 unknowns) from the degree-10 solution with least-squares high levels: |F| 3.3e-2 -> 1.43e-2 in 60 LM steps,
  still decreasing ~0.3%/step, low jet moved 0.75 (bounded), top coefficients grew to 1.7e3. Not a clean floor:
  inconclusive by itself; consistent with the count (22 conditions on a 6-manifold). Free slice (C0, |u0| free,
  150 steps, lmf_f11free.txt): 3.3e-2 -> 1.21e-2, decrease slowing to ~0.04%/step, |grad| falling, low jet moved
  0.8 (bounded): levelling off at ~1.1-1.2e-2, i.e. a positive local minimum near this branch (numerical).

R16 (free slice at the degree-10 solution, newcond2.py ... free startfixed noid): the 46 degree-10 conditions on the
  6-jet are independent (gap 3.9e-7 | 2.5e-11), so with C0 and |u0| free pi_6(Z_10) is an 8-manifold there; the 22
  new degree-11 conditions have a differential of full rank 8 on it (sv 3.7e-3 .. 5.1e-5), residual 0.033:
  overdetermined by 14.

## Dead ends
- e-chart N=9 homotopy from pol_e8_N8 (L5 slice): tau -> 0.998 with |w| growing ~ (1-tau)^-0.2 (6e3); stopped
  (path seems to end at infinity; not evidence of nonexistence, other starts/slices open).
- VarPro with LM (scipy trf) on the low jet: drifts to |yL| ~ 1e4 (e-chart) or to huge coefficients (s-gauge),
  following spurious O(|r_H|) directions of the Kaufman Jacobian. Use tsvd/manifold Newton instead.
- Projected GN directly at e-chart N=8 and s-gauge N=9: Newton steps 0.3-5, backtracking stalls (far start).

## Next steps
1. s-gauge N=9 by homotopy (running: h9b; tau reached 0.92, fails near 1: |w| grows linearly).
2. Counts with C0, |u0| free (2 more dims) and at other branches; exact (mod p) rank of M at rational jets.
3. e-chart N=8 = s-gauge N=9 (coordinate change e(p,b,s)); transform once s-gauge N=9 exists.
4. (done, R6) principal part of chi. Open: closed form of its lower-order terms; next hidden conditions.
