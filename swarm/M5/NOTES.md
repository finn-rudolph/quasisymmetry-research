# M5 notes (open item 3: near precise QA / QH, does the Boozer breaking tend to zero?)

Status 11-14 13:20: HANDED BACK (context). QH H1 still running in the background (bz3_QH_H1.txt); see SUMMARY 5-6 and Next steps.

## SUMMARY (read first; all numerical, float64, CLAIM level)
1. ARTEFACT in L1's optimiser (and my first A-series runs): traced lines start at points fixed in space; the
   optimiser moves the magnetic axis into the middle of the lines, shrinking the sampled surfaces (axis shift
   +0.047 Delta for L1's QA s<=.3 field, +0.11 for my A3, +0.20 for L1's QH field; Delta = R_bdy - R_axis at
   phi=0). L1's QA radius table is optimistic (in2: 3e-6 at true rho=.3, not 1e-6); L1's QH optimum sat its
   's=.2' line on the axis (explains the failed QH validation). Fixed in boz3.py: lines at fixed distances
   rho*Delta from the ACTUAL axis, axis motion in the Jacobian.
2. Structure: the residual breaking is orthogonal to every well-conditioned field direction (sv > 1e-5 of max)
   for K = 100/200/400 modes, though each surface alone is fixable (QS on one surface easy, on a volume needs
   ill-conditioned directions: Garren-Boozer seen numerically). Steps are limited by second-order terms
   |r2| ~ 3 |da|^2; linear model exact below |da| ~ 5e-5.
3. QA, axis-relative, rho<=.3, K=200, lam=0 (B1/B2, from my A3 field): total breaking (6 lines) 7.9e-6 -> 2.47e-7
   in ~80 LM steps, field change from the precise-QA vacuum field 0.63% -> 1.05%. Steady linear convergence
   (~4-6%/step, d ln b/d dB steepening -490 -> -1088) until it 51, then a STALL (it 51-79, per line frozen at
   6-17e-8, lin floor/breaking 0.67). Field B2_end.npz VALIDATED on 6 independent axis-relative surfaces
   (rho = .025...275): max mode <= 7e-8, rms <= 1.3e-7 (precise QA: max 3-7e-5, i.e. ~1000x lower).
4. The K=200 stall is (at least partly) resolution: at the stall point K=400 lowers the linear-model floor from
   1.66e-7 to 3.2e-8, but the nonlinear steps gain only ~0.2-0.4%/step (K4: 2.472e-7 -> 2.367e-7 in 8 steps,
   lin floor 3.9e-8): K=400 also stalls, by curvature.
   The profile at the stall is flat in rho (inner lines not smaller), i.e. NOT the rho^k pattern of a near-axis
   obstruction. Verdict for QA: no floor established down to ~1e-7 at rho<=.3; neither is geometric decay to 0:
   progress is limited by ill-conditioning + curvature (second-order terms ~3|da|^2) and by K.
5. LOCAL MINIMUM (quadsub_K4.txt, quadsub.py at the K=400 stall, total 2.367e-7): 94% of the linearly reachable
   residual sits in 10 directions with sigma ~ 3e-7 sigma_max. In those 10 directions the quadratic model
   r0 + A t + Q[t,t]/2 (Q by finite differences, |Q_ii| up to 0.9) is accurate to 1e-10 even at |t| = 1e-2 (1%
   field change) and its minimum is 2.359e-7 (8 starts, same point); actual 2.357e-7. Hessian of |r|^2 there is
   positive definite (eig 1.3e-12 .. 7.6e-9). So the stall is a genuine local minimum of the K=400 problem: a flat
   valley floor (1% field changes alter the breaking by 0.4%). K=200 -> 400 lowers it only 4% (2.47 -> 2.36e-7).
   VERDICT QA (rho<=.3): the breaking LEVELS OFF at ~1e-7 rms / ~5e-8 max mode in this basin, ~1000x below
   precise QA, ~1% field change away. Not shown to be physical: profile flat in rho (no rho^k near-axis
   pattern), one basin, 6 lines. Decisive next test: floor F(rho_max) for rho_max = .15, .3, .6 (GB: ~rho_max^k).
6. QH H1 (boz3, axis-relative lines rho = .05,.1,.2,.3,.4,.5, K=200, 20 transits, nhel 1, MAXSTEP 3e-3, from the
   Neumann QH field; bz3_QH_H1.txt): start rms/line 3.7e-4..2.3e-4 (on-axis (0,1) dominant); it 0: 1.2-5.5e-5
   (total 7.3e-5), it 1: 6.1e-5, it 3: 5.9e-5 (rms/line 1.4/1.6/2.0/2.0/1.8/4.4e-5, field change 0.25%); slowing
   fast after the first step (2%, 1.5%/step), innermost line rising: QH looks much harder than QA (start had
   on-axis variation 4e-4). Axis stays put (-0.002 Delta). ~3.5 min/step. Still running at hand-back (run_resume.sh,
   40 steps, started 13:00); not yet validated. If it stalls: quadsub.py there, compare with QA.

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

## Interpretation (how a Garren-Boozer floor would look here)
- With r ~ rho*a, a ~ R/6, an obstruction at order k in r gives a floor ~ |o_k| (rho/6)^k at radius rho
  (relative to B00, R = 1): at rho=.3, k=3: 1.25e-4 |o_3|, k=4: 6.5e-6 |o_4|. B2's 1.7e-7 at rho=.3 bounds
  |o_3| < 1.4e-3, |o_4| < 0.026 for the best field found, i.e. well below generic O(1) near-axis coefficients.
- The pattern of an order-k obstruction is b(rho) ~ rho^k at the optimum (inner lines 6^k times smaller than
  rho=.3). B2's profile is flat (8.5e-8 at rho=.05 vs 1.7e-7 at .3): the remaining breaking is removable-order
  content (on-axis / first order) that the ill-conditioned optimiser has not removed, not an obstruction pattern.
- A sharper test (not done): weight line i by rho_i^-k (k = 3, 4), so that the objective measures the order-k
  coefficient uniformly; an obstruction shows as a floor of the weighted objective.

## Next steps
1. QH H1: let it finish (or restart from bz3_precise_QH_K200_H1.npz as START, same command, new tag); then
   SPEC_AXIS=1 swarm/sw run M5 swarm/M5/spec2.py precise_QH swarm/M5/bz3_precise_QH_K200_H1.npz
   "0.025,0.075,0.15,0.25,0.35,0.45,0.6" 40 1 128 0 swarm/M5/val_axis_QH.jsonl   (SW_MEM_GB=4).
   Does QH also reach a local minimum (stall + quadsub), and at what level vs QA?
2. QA beyond the K=200 stall: K=400 (start_K4.npz = B2_end.npz; bz3_QA_K4.txt) gains only ~0.4%/step. Better
   optimiser needed for the curved, ill-conditioned valley: e.g. quadsub.py (quadratic model with the r.Q
   Hessian term in the subspace of the residual-carrying singular directions; untested), or homotopy in K.
3. Sharper obstruction test: weight line i by rho_i^-k (k = 3, 4) (see Interpretation).
4. Radius dependence with axis-relative lines (rho <= .15, rho <= .5) and a clean start from the Neumann field.
Commands: QA  SW_MEM_GB=4 swarm/sw run M5 swarm/M5/boz3.py precise_QA swarm/M5/neu_precise_QA_40x26_o0.18.npz START 200
  0.05,0.1,0.15,0.2,0.25,0.3 30 0 0 ITERS TAG   (env BZ_MAXSTEP, BZ_VERBOSE; output bz3_*.txt/.jsonl/.npz)
