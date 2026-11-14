# M5 notes (open item 3: near precise QA / QH, does the Boozer breaking tend to zero?)

Status 11-14 10:33: QA axis-relative run B2 (boz3, rho=.05..3, K=200, lam 0, from B1 it1) running: bz3_QA_B2.txt, ~35 s/it after speed-up (rsqrt, one thread per line), 3-6%/it. QH next.

## Setup
- `vac.py`: copy of swarm/L1/vac.py (load() looks in swarm/M5 then swarm/L1; DESC data precise_QA.npz /
  precise_QH.npz are read from swarm/L1, not copied).
- Starting fields copied from L1: neu_precise_QA_40x26_o0.18.npz (Neumann field of the precise-QA boundary, G=1),
  neu_precise_QH_48x24_o0.12.npz, boz_precise_QA_K200_r0.3_l1e-05_in2.npz (L1's last QA optimum, s<=.3),
  boz_precise_QH_K200_r0.5_l0.001_mid.npz (L1's QH optimum, not validated).
- `spec2.py`: validation on independent lines at any s (start R = R_axis + s (R_bdy - R_axis) on the plane phi=PHI0),
  prints max and rms breaking, top modes, fit residual. usage in the docstring.

## Results
- R1 (validation of L1's in2 QA field, val.jsonl, spec2.py, 60 transits): max breaking/B00 at s = .05/.1/.15/.2/.25/.3 =
  3.9e-7 (0,4) / 7.0e-7 (1,2) / 1.1e-6 / 1.1e-6 / 5.0e-7 / 8.1e-7; outside the region s=.35/.4: 3.0e-6/6.2e-6.
  rms breaking (all non-symmetric modes) 5e-7 .. 1.5e-6. Measurement converged: NSTEP 128 = 256 to 3 digits
  (val_in2_n256.txt); fit residual 5e-8 (s<=.2). So L1's QA claim holds on independent surfaces. Note: near the axis
  the residual is on-axis B variation (0,3),(0,4) ~3e-7 (order r^0, removable in near-axis theory), and (1,2) does
  not scale ~ s: the optimum is not limited by a near-axis obstruction there.
- boz2.py: Jacobian = exact tangent-linear of the RK4 trace (FD check rel err 1e-7, cols 0/7/100/199), 2 lines
  K=200 in 10 s incl. compile; iota of each line is a GN unknown (FD column); LM path search over damping.

- R2 (bz_QA_A1.txt): continuation lam=0. Linear-model floor (all 200 directions) ~8x below the achieved value at
  every iteration: steps are limited by nonlinearity (second order in the step ~ (dB)^2 ~ 1e-7..1e-6), not by
  the basis. NSTEP 64 is NOT accurate enough (breaking differs by 2e-8 at s=.05 vs NSTEP 128; nstep_test.py).
- Cost (QA, 6 lines, 30 transits, K=200, 4 cores shared): primal trace 7-14 s, Jacobian 25-30 s.
  boz2.py now also does chord steps (same SVD, new residual; BZ_CHORD, default 4) and a parabolic iota polish
  (used by runs started after 10:20; A1 runs the older version).

- R3 (linfloor.py at the A1 it-6 field, total breaking 9.35e-7): linear-model floors over all 6 lines:
      rcond         1e-2   1e-3   1e-4   1e-5   1e-6   all
      K=100         9.2e-7 9.2e-7 9.2e-7 5.1e-7 3.1e-7 3.1e-7
      K=200         9.2e-7 9.2e-7 9.2e-7 5.4e-7 9.7e-8 9.0e-8
      K=400         9.2e-7 9.1e-7 9.1e-7 9.0e-7 9.2e-8 8.2e-8
  The residual is orthogonal to every direction with singular value > 1e-5 of the largest, for K = 100, 200, 400:
  more modes add no well-conditioned way to remove it. Each line ALONE can be fixed to 2e-8..2e-7 with rcond 1e-4
  directions (s=.05: 2.4e-7 -> 2.6e-8): the lines conflict (QS on one surface is easy, on all surfaces together it
  needs ill-conditioned directions: the Garren-Boozer structure seen numerically). The linear floor stays at
  ~0.10-0.13 x the current breaking along the whole A1/A2 path (no local minimum approached).
- Chord steps (same SVD, new residual) never accepted in A2: the second-order error needs ill-conditioned
  directions too (intrinsic curvature). Default BZ_CHORD is now 0.

- A-series totals (6 lines fixed in space, s=.05..3; bz_QA_A1/A2/A3.txt): 2.03e-6 (L1 in2) -> 9.35e-7 (A1 it6)
  -> 7.27e-7 (A2 it3) -> 5.7e-7 (A3 it4), ~5%/it at the end, field change 0.30% -> 0.63%. Validation between the
  traced lines (A2 it3 field, s=.025...275, val.jsonl): max 0.9-3.3e-7, no overfitting. Momentum extrapolation
  along the previous step never accepted (steps parallel, cos 1.00, but a longer step is worse).
- R4 ARTEFACT (axis.py): the magnetic axis of the optimised fields moved outward, INTO the middle of the traced
  lines: axis at phi=0 shifted by +0.0002 (Neumann field), +0.047 (L1 in2), +0.110 (A2 it3) in units of
  Delta = R_bdy - R_axis(DESC) = 0.0854. With start points fixed in space the sampled surfaces shrink (the line
  "s=.3" is at distance .19 Delta from the axis), and lines at s<=.12 sit on the inboard side. Evidence: near the
  axis the (1,2) mode does not vanish as s -> 0 (3.1-3.3e-7 at s=.005...04: those lines are ~.1 Delta from the
  axis), iota has its extremum at s~.12. Relative to the true axis the A3 field has breaking 2.1e-7 at rho=.05 but
  6.3e-6 at rho=.3 (boz3 start). So part of the 'progress' of L1 (radius table) and of A1-A3 is the optimiser
  shrinking the sampled region, not better QS. All radius statements must use axis-relative lines.
- Same artefact for L1's QH optimum (boz_precise_QH_K200_r0.5_l0.001_mid.npz): axis shifted +0.199 Delta
  (Delta_QH = 0.0598; Neumann QH field -0.0006): L1's traced line "s=.2" sat almost ON the axis and "s=.5" at
  rho ~ .3; this explains L1's failed QH validation (1.8e-3 at "rho .5").
- boz3.py: start points x0_i = (R_ax + rho_i Delta, 0, Z_ax) of the current field; Jacobian includes the axis
  motion (implicit function theorem on the period map + tangent-linear in x0); FD check rel err 1e-5..6e-7.

- R5 axis-relative profile of the A3 field (SPEC_AXIS=1 spec2.py, val_axis.jsonl, profile.py; axis +0.124 Delta):
  rms breaking at rho = .02/.05/.1/.15/.2/.25/.3/.35/.4 = 1.3e-7/2.3e-7/3.1e-7/3.0e-7/1.2e-6/3.9e-6/1.0e-5/2.5e-5/
  5.4e-5: small only inside the region the drifted lines covered (rho <= .18), steep growth outside (local powers
  4-8: (1,2) ~ rho^4.2, (4,1),(6,1) ~ rho^7.5). Near the axis (1,2) ~ rho^0.9 (first order, sane).
- B1 (boz3, axis-relative lines rho=.05..3, from the A3 field): start 1.6e-7 .. 7.4e-6; it 0 total 7.9e-6 -> 2.9e-6.
  b10 (symmetric (1,0) amplitude) = 0.12 rho: radius gauge, linear.

- Speed-up (boz3): rsqrt instead of pow(-1.5) and one thread per line: 3x (35 s per LM iteration, 6 lines, K=200).
  With axis-relative lines the momentum extrapolation is accepted (both trials) in B2.

- R6 nonlinearity (BZ_VERBOSE, one LM iteration at B2 it3, total 2.346e-6): linear prediction exact for steps
  |da| <= 5e-5 (reduction only 0.6%); |da| = 4.8e-4: predicted 2.225e-6, actual 2.329e-6; |da| = 3.2e-3: predicted
  1.55e-6, actual 3.2e-5. Second-order term |r2| ~ 3 |da|^2 (both points). Any step that would remove a sizeable
  part of the breaking at first order is ~1e-3 or larger and its second-order breaking (3e-6) exceeds the gain:
  the progress per step is limited by curvature, not by the basis (lin floor 0.12 x breaking, K-saturated).

## Next steps
1. Validate L1's in2 QA field on independent lines (s = .05...4) and check the measurement (NSTEP, transits).
2. Faster optimiser boz2.py: tangent-linear Jacobian assembled from one GEMM over all RK stage points (instead of
   the K-column scan), LM path search with cheap primal-only trial evaluations, more lines (6) per region.
3. QA: lam -> 0 continuation from in2, breaking vs field change dB, K = 200 / 400; validate each stage.
4. QH: 6 lines in s <= .5, smaller steps; validate between the lines.
