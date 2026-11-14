# M15 NOTES: class (b) at chart stage 11 (continues M2, M9)

STATUS (14 Nov 14:55): fixed-slice minimisation from M2's point levels off at obj 3.85e-5 (start 1.35e-4); next:
quasi-Newton (cgn2.py) to converge it, free slice (8-dim), b1, b2 (being taken to stage 10), new branches, walks.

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

R2a (quasi-Newton, cgn2.py, from the R2 endpoint, runs/cgn2_M2q.txt): obj 3.852e-5 -> 3.808e-5 in 8 its, |grad|
  ~1e-10, GN Hessian eigenvalues 1e-12 .. 3.5e-7 (one nearly flat direction): the local minimum value on this branch is
  ~3.8e-5 (rho .5), about 1/3.5 of the start, beta0 .40 -> .32, D0 -.54 (stable). (|u0| printed as 2.000 is a print
  bug: X_s(0) already includes 1/rho; |u0| = 1.)
R2 (cgn from M2's point, fixed slice, rho .5; runs/cgn_M2a.txt, endpoint runs/cgn_M2a.npy): obj 1.355e-4 -> 3.85e-5
  in 30 GN iterations (trust radius .1-.2 in the 6-jet), linear model accurate, levelling off (last steps -0.3%/it,
  GN floor of the linear model rose to 2.9e-5 = 75% of obj: near a critical point). The 6-jet moved 4.3 (rho .5
  units), coefficients of degree 7-11 grew from ~1 to 6-46; s46 (46th sv of the stage-10 conditions) 3.9e-8 -> 8.5e-9,
  smallest sv of the stage-11 conditions on the base 1.2e-5 -> 1.2e-6 (one direction flattening).
  Interpretation so far: a positive local minimum of the stage-11 residual on this branch at ~1/3.5 of the start.

R3 (exact counts mod p, two primes 67108859 and 33554393; chartp.py = chart residual over F_p / Q, validated against
  the float residual (rel. 3e-16) and Q mod p == F_p (test_chartp.py); pcount.py): at a RANDOM 6-jet (s-gauge sfix,
  fixed slice), the stage-N elimination matrix M (levels 7..N, exact by the affine property, columns F(e_j) - F(0))
  gives 15, 25, 32, 45, 64, 91 conditions on the 6-jet for N = 7..12; top block at level l: kernel 2l+6, cokernel
  C(l-1,2) (Raychaudhuri at degree l-3), l = 7..12. So new conditions per stage: 10, 7, 13, 19, 27; for N = 11, 12
  exactly C(N-1,2) - (2N+4) (the level-(N-1) top kernel couples fully into the level-N cokernel, nothing older does):
  stage 11 adds 45 - 26 = 19 (exact, generic). M2/M9's float counts at solution points are 15, 25, 33, 46, 65, 92:
  ONE more from stage 9 on. dropcheck.py: the drop (rank M9 = 376 vs generic 377, sv 7e-7 | 3e-17) is already
  present at stage-6, 7, 8, 9 solutions of branch b1, i.e. it comes from Z_6 (the low equations), not from class (b).
  The NEW counts per stage agree (generic exact = float on the family): 13 at stage 10, 19 at stage 11.
  Why not exact points of Z_10: pi_6(Z_10) is cut out by 46 nonlinear conditions on the 6-jet (52-dim Z_6); an F_p
  point needs a solution of a 46 x 46 polynomial system mod p (no seed for Hensel lifting; no rational points known),
  so the brief's exact version at points of the family is out of reach; the exact statements are generic ones.

## Dead ends
(none yet)
