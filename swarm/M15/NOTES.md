# M15 NOTES: class (b) at chart stage 11 (continues M2, M9)

STATUS (14 Nov 19:45, M15 handing back; summary for a successor; write-up in result.md):
1. Exact (mod p, 2 primes): at generic 6-jets stage N puts 15,25,32,45,64,91 conditions on the 6-jet (N=7..12); top
   block at level l: ker 2l+6, coker C(l-1,2); new conditions per stage C(N-1,2)-2N-4 for N>=11 (19 at stage 11).
   On solutions the counts are +1 from stage 9 (rank drop already on Z_6). (R3)
2. Numerical: structured search of the class-(b) family pi_6(Z_10) (stage 10 exact, fiber exact, base trust-region
   GN / Newton): on 6 branches the stage-11 residual falls by factors 4-16 along long curved valleys; GN floors stay
   10-60x below; at b1 the Hessian is indefinite (Newton keeps descending). No zero, no minimum established. M9's
   local "end at 11" does not extend along the family: stage 11 is OPEN. (R4-R7)
3. Family locally a graph over 2-jets (rank 8 projection, free slice). High-order coefficients grow along valleys.
Next: AD second derivatives (faster Newton), degeneration measure along valleys, more branches (see result.md Sec. 4).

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

R4 (first global round; cgn2.py = structured quasi-Newton, trust region on the 6-jet; free slice = C0, |u0| free,
  8-dim base; logs runs/cgn2_<tag>.txt; branches: br15_<tag>.txt / branch15.py, rho .3 homotopy to stage 10):
  | branch (C0, u0, seed) | slice, rho | obj start -> end (its) | state at end | 1-jet at end |
  | M2 (.7, 1)            | fixed .5   | 1.35e-4 -> 3.78e-5 (42) | flat direction, GN eig 1e-12..3.5e-7 | beta0 .31 D0 -.53 |
  | M2                    | free .5    | 3.78e-5 -> 3.43e-5 (30) | still -0.1%/it | C0 .69 u0 1.00 |
  | b1 (M9, .7, 1)        | free .3    | 5.81e-4 -> 1.18e-4 (24) | stalled (tr -> 5e-8) | beta0 1.22 D0 .50 C0 .75 u0 1.04 |
  | b2 (M9, .7, 1)        | free .3    | 1.56e-3 -> 1.80e-4 (20) | still -10%/it | C0 .71 |
  | A (.3, 1, seed 1)     | free .3    | 1.64e-3 -> 1.88e-4 (20) | still -9%/it | C0 .25 u0 .93 |
  | B (.7, 2, seed 2)     | free .3    | 7.86e-7 -> 6.01e-7 (19) | stalled (tr -> 2e-6) | beta0 1.17 D0 -.13 u0 2.07 |
  | C (-.5, 1, seed 3)    | free .3    | 4.01e-3 -> 1.09e-3 (20) | still -1%/it | C0 -.53 D0 .05 |
  New branches A, B, C reached stage 10 by the rho .3 homotopy (36 steps for A; |F| 3e-12 scaled); b2 too (M9's stage
  9 -> 10 at rho .3). |u0| hardly moves in the free runs (no drift to the symmetric limit e_s0/|u0|^4 -> 0).
  obj values are not comparable across |u0| (rows scale by k^(a-2l) under x -> kx: R1, R2 k^-2l, R3pb k^(1-2l),
  R3ps, R3bs k^(-1-2l); e_s -> e_s/k^4, C, |u| -> /k): B (|u0| = 2) is ~e_s0/|u0|^4 = 1/16 in the |u0| = 1 normalisation.

R5 (the stalls were numerical; anal.py at the endpoints): b1 (free): obj 1.18e-4, GN floor 2.0e-6, conditions on the
  8-dim base sv 1.1e-3 .. 1.2e-6; B (free): obj 6.0e-7, GN floor 1.5e-8. Projection of T pi_6(Z_10) to the K-jet at
  b1: rank 5 on the 1-jet, 8 on the 2-jet (smallest sv 2e-3): the class-(b) family is locally a graph over 2-jets.
  objrho.py (A: start br15_A_N10, then cgn2_Af, cgn2_Af2): obj 1.64e-3 -> 1.88e-4 -> 1.01e-4 at rho .3;
  0.270 -> 0.031 -> 0.016 at rho .5; 7.72 -> 0.88 -> 0.47 at rho .7; 268 -> 30 -> 16 at rho 1 (gaps of M10 and of the
  fiber block stay 6.6-8.8 decades). So the residual decrease is not a weighting artefact.

R6 (pure GN, aggressive trust region, b1 from the b1g point; runs/cgn2_b1h.txt): obj 9.33e-5 -> 6.49e-5 in 10 its; steps
  of .05 in the 6-jet rejected (ratio < 0), trust radius down to 6e-3; GN floor stays 1-2.5e-6 (25-50x below obj):
  a strongly curved valley, GN crawls. -> newton.py (trust-region Newton, Hessian of obj^2/2 on the 8-dim base by
  central differences of the exact projected gradient, gradients transported between base bases); runs/nt_b1.txt.

R7 (newton.py on b1 from the b1h point; runs/nt_b1.txt): Hessian of obj^2/2 on the 8-dim base (central differences of
  the exact projected gradient, h = 2e-3) is indefinite: eig -2.8e-9 .. 2.1e-7 (GN part 2e-12 .. 2.1e-7). Steps .03,
  .06, .12 with ratio 1.00, 1.08, .97, then .17; 12 steps: obj 6.41e-5 -> 3.93e-5, still -5%/step, min eigenvalue
  -0.7e-9 .. -4.8e-9 at every step (4.5 min/step). A saddle-type region
  of a curved valley, not a minimum. Also anal.py at A's endpoint: obj 1.01e-4, GN floor 9.7e-6, C0 = .232 (drifting
  down), family again a graph over 2-jets (2-jet projection rank 8, smallest sv 9e-4).

R8 (radius.py, growth rate (c10/c4)^(1/6) of max coefficients, rho = 1 units): b1 4.91 -> 4.82 -> 4.78 -> 4.73 along
  start, b1f, b1h, Newton (obj 5.8e-4 -> 5.1e-5): no degeneration on b1. A 4.54 -> 8.19, M2 1.95 -> 4.11 (radius
  shrinks along those valleys).

## Dead ends
- PSB quasi-Newton correction of the Gauss-Newton Hessian (cgn2.py qn=1 before 18:40): secant pairs from tiny steps and
  noisy projected gradients made S indefinite and huge, the trust region collapsed (b1f, Bf "stalls"). Use qn=0.
(none yet)
