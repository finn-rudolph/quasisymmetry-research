# M5 notes (open item 3: near precise QA / QH, does the Boozer breaking tend to zero?)

Status 11-14 10:10: boz2.py (fast Jacobian, checked vs finite differences 1e-7) running: QA lam=0 from L1's in2, 6 lines s<=.3 (bz_QA_A1.txt).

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

## Next steps
1. Validate L1's in2 QA field on independent lines (s = .05...4) and check the measurement (NSTEP, transits).
2. Faster optimiser boz2.py: tangent-linear Jacobian assembled from one GEMM over all RK stage points (instead of
   the K-column scan), LM path search with cheap primal-only trial evaluations, more lines (6) per region.
3. QA: lam -> 0 continuation from in2, breaking vs field change dB, K = 200 / 400; validate each stage.
4. QH: 6 lines in s <= .5, smaller steps; validate between the lines.
