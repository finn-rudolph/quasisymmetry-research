# M16 NOTES (vacuum class (b): formal jets away from symmetry; near-axis tower about a 3D axis)

Status (14 Nov, ~19:00, returning: context): RESULT in result.md. Vacuum class (b) as the witness system
(Lap chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1). Exact: symbol kernel L+5, C(L-2,2) genuine conditions per
level, transfer rank L-1 of L+4 (5 junk directions per level), seeds rigid. Numerical (clean gaps): non-symmetric jets
exist through stage 9 with generic dimensions. COUNT: stage 10 overdetermined by 5 (28 conditions, affine in X_9, blind
to junk, gauge-covariant: section of a rank-28 bundle over a 23-dim base); no stage-10 non-symmetric jet found (0/12
paths). Earlier claims withdrawn: rank-27 (R5), "isolated at stage 10" (R2/R6). Part 2 (near-axis 3D axis) not run.
Next: see result.md 'Next steps' (theorem for Sec. 4; deflated search near G0 = 0; P_4^vac/P_5^vac with P2's code).

## Formulation (R1, derivation by hand; to be checked numerically)
Vacuum B = grad chi, chi harmonic, weak QS u with div u = 0, [u,B] = 0, u(F) = 0, B x u = grad psi.
Class (b) needs C = u.B = c(psi) != 0 (L4 H2v); normalise c = 1. Then L_u B^flat = d(u.B) = 0, so S_u B = 0 and
u(F) = 2 B^T S_u B = 0 follow. Class (b) local system (the WITNESS form, bilinear):
    Laplace chi = 0,  div u = 0,  [u, grad chi] = Hess(chi) u - (grad u) grad chi = 0,  u . grad chi = 1.
Equivalent chi-only form (u = e/W, e = grad F x grad G, W = e.B = det(gF, gG, g chi)):
    T := det(gF, gG, gH) = 0  and  Q := det(gF, gG, gW) = 0  (Q = 0 <=> div u = 0 <=> C constant on flux surfaces;
    [u,B] = 0 is automatic once T = 0). Symbols: sigma_T = 2(e.xi)(B.xi)^3, sigma_Q = 2(e.xi)(B.xi)^2((B x gF).xi):
    characteristic scheme on the null cone has degree 8 (T alone) / 6 (T and Q); symmetric solutions use 2 per degree.
Levels for exact elimination (bilinear form): chi_k -> k, u_k -> k+1; every bilinear monomial of an equation at
degree d has level sum d+3, so stage L (top level L) is affine in the levels > L/2 (as in M2).

## R1 (tools, checks) -- vj.py, seeds.py, test1.py
- vj.py: Ring (truncated series in x,y,z, float or exact mod p=67108859), Stage(L) layout by level, residual and
  exact Jacobian of the bilinear system; harmonic chi by free monomials (z-exponent <= 1). seeds.py: exact
  axisymmetric (chi = a phi + f, u = (-y,x,0)/a) and translation-invariant seeds.
- test1.py 5: both seeds solve stage 5 exactly mod p (|F| = 0) and in float (5e-16); Jacobian = FD to 9e-10.
  At a random (non-solution) point mod p the Jacobian has full row rank (115 = #eq): the identity
  div[u,B] + B(div u) = 0 is a nonlinear syzygy (coefficients depend on B), so it lowers the rank only AT solutions.

## R2 (exact mod p, test2.py, test2_L9.txt): symbol and seed kernel
- Symbol at level L (constant coefficients, depends on B0, u0 only; same at random and seed level-1 data):
  kernel L+5 (L>=2; L=1: 5), cokernel = C(L-1,2) syzygies + C(L-2,2) GENUINE integrability conditions on lower
  levels (first one at level 4: 1, 3, 6, 10, 15, 21 at L = 4..9).
- Generic count (conditions independent): d_L = dim Z_L = 5,12,20,28,35,40,42,40,33,20,0,-28 (L=1..12) incl. gauge
  (3 rotations + 2 scalings) and the level-L symbol kernel (L+5, always tangent). W_{L-1} := pi_{L-1}(Z_L):
  W_8 = 19, W_9 = 5 = gauge only, W_10 = 20 - 36 < 0. So by count: non-symmetric 9-jets of stage-10 solutions are
  ISOLATED mod gauge, and stage 11 puts 36 conditions, affine in X_10 (15-dim), on them: overdetermined by 21.
- Axisymmetric seed (stage 9): rank J = 553 (generic at solutions <= 561 = #eq - C(9,3)), projection of ker onto chi
  d-jets = 2d+6 for d = 3..7 (= axisym 2d + phi + 4 rigid + helical; L4's 2d+7 counted the constant): rigid.

## R3 (numerical, float64; cont.py, run1.py, run2.py, run3.py; jets in runs/)
- Continuation (min-norm Gauss-Newton, homotopy F(X) - (1-t)F(X_pad) from the padded lower solution, top level
  pre-filled by least squares, x-scaling gauge balanced per stage) from random stage-4/5 starts: every stage up to 8
  reached on 4/4 seeds with rank = #eq - C(L,3) and dim T Z_L = 28, 35, 40, 42, 40 (L = 4..8) = generic count;
  jets non-symmetric (strain eigenvalues +-sigma != 0 at the point), non-degenerate (cos(B, grad F) != 0,
  grad F x grad G != 0, u not parallel to B).
- Projections of T Z_8 onto levels <= K: [5,12,19,22,22,22,27,40]: levels 5, 6 are determined by the 4-jet there.
- Seed 3 (b3): stage 9 non-symmetric (dim 33 = count, clean gap 1e-8|7e-16, proj [5,12,14,14,14,14,14,19,33]);
  stage-10 homotopy converged, but the end point is SYMMETRIC: |S_u| vanishes to degree 6 (1e-15 relative), and
  the kernel projections are the symmetric pattern 2d+6 ([5,10,12,14,16,18,20,22,29,44], as at the axisymmetric
  seed). Seeds 0, 1, 2: stage 9 stalled (tolerance/conditioning, or path through G0 = 0). -> apolar row/column
  scaling (sqrt(alpha!/d!)) added to the Newton steps; tolerance 1e-10 in the homotopy; run3.py (12 seeds) running.

## R4 (numerical; run3.py with predictor-corrector track(), nexttest.py, logs runs/run3_c.txt, run3_d.txt)
- Paths: d20, d21 (and c14): non-symmetric through stage 8, then the stage-9 homotopy ENDS ON THE SYMMETRIC LOCUS
  (S_u = 0 to degree 5 at 1e-15, kernel projections 2d+6); b3: non-symmetric at 9, symmetric at 10. No path has
  produced a non-symmetric stage-10 solution so far. Note dims: symmetric 8-jets ~17 mod gauge vs non-symmetric
  W_8 = 14 mod gauge (count); at stage 10 symmetric ~19 vs non-symmetric 0: the symmetric component dominates.
- nexttest.py (M9's test): level-8 conditions (15) on T Z_7 and level-9 conditions (21) on T Z_8 have FULL rank at
  non-symmetric jets (b3_L7, b3_L8, c14_L8; clean gaps), residual in range: the generic count holds through stage 9.
  Level 10 (28 conditions) at b3_L9: rank 27 on T Z_9 (33), gauge-fixed (28 dims): singular values decay smoothly
  to 1e-9 (no clean rank): b3_L9 sits near a degenerate set (its stage-10 path went to the symmetric locus).
- Calibration needed: nexttest at an EXACTLY symmetric jet (axisymmetric seed) must give c = 0.

## R5 (numerical; calib1.py, rank10.py, cgn.py; logs runs/cgn_*.txt)
- Calibration (calib1.py): at EXACT axisymmetric (stages 8, 9) and translation-invariant (stage 9) seeds the next-stage
  conditions vanish (|c| ~ 1e-15) and their differential along T Z_L has rank 12-13 (vs 21/28 at non-symmetric jets).
- Correct tangent cut: J_9 at non-symmetric jets is ill-conditioned but regular: rank 561 (= #eq - C(9,3)), smallest
  kept singular value 5e-11, then 1.6e-15 => dim T Z_9 = 33 (the 1e-9 cut used before was too coarse).
- [RETRACTED in R6: artifact of a missing dP F term] STRUCTURAL RANK DEFECT AT LEVEL 10: at every non-symmetric stage-9 jet tested (b3_L9, d22_L9, 7 random-walk
  samples near d22) the 28 level-10 genuine conditions have rank 27 along T Z_9 (33-dim; clean gaps 8.6e-10|1.5e-15,
  5.8e-7|2.3e-14), also on the gauge-fixed 28-dim slice. The 14-dim level-9 symbol kernel enters them with rank 9
  only (5 directions unseen until level 11). Levels 8 and 9 have full rank (15, 21). So c: Z_9 -> R^28 has a
  27-dim image locally: c = 0 is 28 equations on 27 effective unknowns (cf. M10's o = Phi(lambda), R^3 -> R^4).
- d22 (sigma = |S_u(0)|/|grad u(0)| = 0.95, strongly non-symmetric, non-degenerate): stage-10 homotopy fails at
  t = 0.003. Constrained LM on the gauge-fixed Z_9 (cgn.py, |c| relative to the level-10 inhomogeneity) running.

## R6 (CORRECTION; dtrue.py, transfer.py)
- The level-(L+1) conditions are c(X) = P(X_1) F_top(X), P = projector onto the cokernel of the level-(L+1) symbol,
  which depends (linearly through the symbol) on the level-1 data X_1. nexttest/rank10/cgn differentiated with P
  frozen. With the exact derivative (dP = -(P dA A^+ + (A^+)^T dA^T P), dtrue.py) the 28 level-10 conditions have
  FULL RANK 28 along T Z_9 at d22_L9, b3_L9 and the LM end point (and the normalised c_rel has rank 28 on the
  gauge-fixed 28-dim slice; smallest singular values 1e-9..1e-10 relative, then 0 or 1e-14). The rank-27 claim of
  R5 is withdrawn; the generic count stands (non-symmetric 9-jets at stage 10 isolated mod gauge, if any).
  The LM crawl (|c|rel 6.2e-2 -> 7e-5 -> slow) was the wrong Jacobian; rerun with the exact one.
- Exact (transfer.py, mod p, generic X_1, X_2): the level-(L-1) symbol kernel (dim L+4) enters the level-L genuine
  conditions with rank L-1 for L = 6..11 (L=4: 1, L=5: 3); at the axisymmetric seed L-3. (Unaffected: these
  directions do not move X_1.)
- Objective pitfall: c_rel = |P F_top|/|F_top| can be lowered without bound by inflating the absorbable (in-range)
  part of the level-10 inhomogeneity through X_9 (exact-Jacobian GN halved c_rel per step while the level-9
  coefficients doubled: the 1/x pattern of a root at infinity; runs/gn2_k22.txt). The LM decrease 6e-2 -> 7e-5 of
  R5 (cgn.py, same normalisation) is therefore not evidence of anything. Fair objective (dtrue.cn):
  c_n = P F_top / |X_2|^L with |B(0)| = 1 (gauge invariant, built from the 2-jet only). gn2.py now uses it.

## R7 (the decisive count; rank1fix.py, transfer.py; exact ingredients + clean float ranks)
- Frame effects: P(X_1) and the syzygy functionals depend on the 1-jet, so any derivative along 1-jet directions
  picks up terms that vanish only at zeros (dtrue.py "with dP" gave rank 24 > 21 at level 9: inflated). Clean test
  (rank1fix.py): T' = {t in T Z_L : t_1 = 0} (P constant there, derivative exact). Results: level 8 on T' (37):
  rank 15 = full; level 9 (T' 35): 21 = full (b3_L8, d22_L8); level 10 (T' 28): rank 23 at d22_L9, b3_L9, d27_L9
  (gaps 3e-9|3e-16, 3e-5|5e-14, 7e-7|2e-15), the 5-dim defect = the 5 directions of the level-9 symbol kernel that
  the level-10 conditions do not see (exact transfer rank 9 of 14, transfer.py).
- COUNT (corrects R2/R6 "isolated at stage 10"): c_10 is affine in X_9 and constant along the 5 junk directions, and
  covariant under the 5-dim gauge group, so pi_9(Z_10) minus Sym is invariant under 5 junk translations + 5 gauge
  motions: dim >= 10 if non-empty, while the 28 conditions have rank <= 33 - 10 = 23 there. Equivalently: c_10 is a
  section of a rank-28 bundle over the 23-dim quotient Z_9/(junk, gauge); after eliminating the 9 effective X_9
  directions: 19 conditions on W_8/G (14-dim). Generic expectation: NO zeros; overdetermined by 5 at stage 10.
  Same bookkeeping at level 9: 21 conditions on Z_8/(junk 5, gauge 5) = 30-dim: fine (W_8 = 9 + 10 = 19, observed).
  Stage 11 for a hypothetical stage-10 jet: 36 conditions, X_10 enters with rank 10 (exact) -> 26 more conditions.
- Consistent numerics: 0 non-symmetric stage-10 solutions from 12 continuation paths (5 ended on the symmetric
  locus at stage 9/10, others stalled at near-degenerate points G0 ~ 0 or failed); fair-objective GN from the
  strongly non-symmetric d22 (sigma .95): c_n 1.6e-7 -> 6.2e-8 in 4 steps and crawling (runs/gn2_n22.txt).
