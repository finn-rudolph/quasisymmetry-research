# M15 NOTES: class (b) at chart stage 11 (continues M2, M9)

STATUS (14 Nov 14:25): solver works (cgn.py); minimising the stage-11 objective from M2's point (runs/cgn_M2a.txt);
b2 being continued to stage 10 (branch15.py, rho .3, runs/br15_b2.txt). Next: free slice, b1, new branches, walks.

## Setting (from M2/M9)
s-gauge chart (p, b, s), u = d_s, sfix layout (`swarm/M2/m2lib.sfix_chart`), fixed slice C0 = .7, |u0| = 1,
e_s(0) = 1 (free slice: C0, |u0| free). Stage N = equations of level <= N. Stage N affine in levels > N/2.
Known: pi_6(Z_10) is a 6-dim (8 free) family at M2's point and on M9's branch b1; stage 11 adds 19 conditions
(elimination rank 805 of M11 870 x 845; 65 = 46 + 19 conditions on the 6-jet). Local residual .021 (M2 point),
2.06 (b1, larger coefficients). Files: swarm/M2/fh_fs10_N10_mp.npy (M2 stage 10), swarm/M9/runs/brr_b1_N10.npy (b1).

## Method (files)
- m15lib.py: mk (sfix chart, rho), rescale (layouts/rho), Stage (identity-free rows, levels), Blocks/structure
  (block SVDs with gap-based ranks: T Z_6, M10, the 46 conditions, base B6, lift dH6, fiber [JnH N10, T11]),
  base_step (linear fiber optimisation), correct_c / correct_fresh (Newton back to Z_10), tr_beta (trust-region LM).
- cgn.py: constrained GN for the level-11 equations on Z_10 (logs in runs/cgn_<tag>.txt).

## Plan
1. Global search of pi_6(Z_10): constrained Gauss-Newton on Z_10 (full 10-jet, F10 = 0 kept exactly) for the
   level-11 conditions g = Q^T F11_new(y + 0) (Q = cokernel of the top block T11, which depends on the 1-jet only);
   many starts (branches, random moves along the family), rho-scaled coordinates.
2. Exact statements mod p where possible (counts, forcing identity).
3. Relate the stage-11 count to M8's codimensions.

## Results
R1 (structure of stage 11 at M2's stage-10 point, rho = .5; t_timing.py, t_dbg.py): stage-11 layout 1095 unknowns,
  1068 identity-free rows; level-11 block: 252 rows x 235 unknowns, top block T11 rank 207, coker 45 (Raychaudhuri at
  degree 8). Columns L (level <= 6) 250, H (7..10) 610, Z (11) 235; rows low 198 (full rank, gap 11 dec), hi 618
  (M10 rank 572, gap 7.6 dec), new 252. Stage-10 conditions on T Z_6 (dim 52): 46 (s_46 = 3.9e-8 at rho .5).
  Fiber part of the level-11 block [JnH N10, T11]: rank 233 = 207 + 26, so 45 - 26 = 19 conditions remain on the
  6-dim base (= M9's count). Full constraint Jacobian (816 x 860) has cond 1e-13 even equilibrated: an unstructured
  null space is polluted (19 spurious base directions); the structured decomposition is clean.
  obj (= min over fiber of |level-11 eqs|, rho .5) = 1.355e-4 at M2's point; linear (GN) floor over the base 5.6e-5.

R2 (cgn from M2's point, fixed slice, rho .5; runs/cgn_M2a.txt): obj 1.355e-4 -> 5.86e-5 in 9 iterations, linear
  model accurate (lin ~ actual), 6-jet moved 1.05; GN floor of the linear model ~2.1-2.3e-5 (stays). Running.

## Dead ends
(none yet)
