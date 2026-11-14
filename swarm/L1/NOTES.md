# L1 notes (lead 1: optimised vacuum fields far from symmetry; exact, or measure the floor)

Status 11-14 01:45 (SUMMARY, read this first)
Verdict so far (numerical, float64, evidence: CLAIM level):
1. The surface-free test nu is the wrong objective/proxy for a floor: local weak QS has functional freedom
   (|B| = f(psi, t+K(psi,alpha)), proof local_weak_qs.md), so nu is nearly blind to near-resonant breaking;
   nu-optimised fields got WORSE Boozer breaking. nu tables below are kept only as a record.
2. Measured on the Boozer breaking itself (boz_opt.py, exact vacuum fields from the DESC boundaries), the precise
   configurations are NOT at a floor: within 0.2-1.4% field change the breaking drops 20-50x (QA) and ~15x (QH):
   QA rms breaking/line ~1.1-1.6e-6 (s<=.3), 2-3.5e-6 (s<=.5), 1.7-6.8e-6 (s<=.8) vs 1.5-7e-5 at the start;
   validated on independent lines (QA s<=.3: max mode 1.0-1.3e-6 at rho .1-.3). QH lines .2/.35/.5: 3.4e-4/
   2.9e-4/2.3e-4 -> 2.8e-6/7.0e-6/7.7e-6 after 8 its (dB 1.3%, boz_QH_K200_mid.txt), still falling ~2x/it at
   the end. BUT NOT VALIDATED: on independent lines (spec_boz_QH_K200_mid.txt) max mode/B00 = 1.6e-5 (rho .2),
   6.2e-5 (.3), 5.1e-6 (.4), 1.8e-3 (.5; iota 1.264, likely an island/broken surface) vs start 4.1e-4 (.2),
   2.6e-4 (.5). With 3 lines and a 1.3% field change the QH optimum overfits the traced lines; needs more lines
   (e.g. 5-6) and a smaller step / stronger anchor.
3. Open: floor vs resolution. K=100 vs 200 gave the same value only with strong LM damping (artefact); with weak
   damping K=200 converges at ~1e-6 (s<=.3). scan7.sh (queued after scan6) runs K=100 and K=400 in s<=.3:
   results in boz_QA_K100_in.txt / boz_QA_K400_in.txt (compare the 'it 7' line with K=200: 1.1/1.3/1.6e-6).
   Saturation at ~1e-6 for K=400 => floor (obstruction or optimiser); clear decrease => no floor seen yet.
   UPDATE 02:15: K=100 (boz_QA_K100_in.txt) reaches the same 1.2e-6/1.3e-6/1.8e-6 (it 5) as K=200; linear-model
   floor at the start 1.85e-6 (K=100) vs 1.64e-6 (K=200): saturated in K. BUT lam*dB = 1e-3*2e-3 = 2e-6 is as
   large as the breaking, so the anchor may set this floor. scan7's K=400 run was cancelled; scan8.sh continues
   the K=200 s<=.3 solution with lam 1e-4 then 1e-5 (BOZ_INIT) -> boz_QA_K200_in2.txt. If breaking keeps
   falling there: floor is the anchor (no obstruction seen); if flat ~1e-6: a floor at this distance.
   RESULT (boz_QA_K200_in2.txt): lam 1e-4 then 1e-5: 1.12/1.31/1.59e-6 -> 6.5e-7/1.0e-6/1.1e-6 at dB 3.0e-3,
   still falling ~10%/it, via singular directions below 1e-4 of the largest (linear model at the restart:
   2.34e-6 with 151 directions, 7.3e-7 with all 200). So: saturated in K, but no hard floor in distance; the
   breaking keeps decreasing slowly and ill-conditionedly as the field moves away. Neither geometric decay
   (exact solution) nor a floor (obstruction) is established.
4. Next steps: (a) longer continuation lam->0 from boz_precise_QA_K200_r0.3_l1e-05_in2.npz, record breaking
   vs dB (limit 0 or not?); (b) K=400 with lam 1e-5; (c) validate in2 on independent lines; redo QH with 5-6 lines; (d) only if breaking reaches ~1e-10:
   nu/Killing/Poincare/mpmath acceptance tests.

## Plan (from MISSION.md, concretised)
1. Export DESC precise_QA / precise_QH (B at volume points in shells of rho, boundary R,Z) -> `desc_export.py` (copy of ORCH/lead1).
2. Exact vacuum basis: B = G grad(phi) + grad(chi), chi = sum_k c_k h_k, h_k = point charges on a winding surface
   offset from the DESC boundary, summed over NFP rotations and the stellarator reflection (x,y,z)->(x,-y,-z) with
   opposite sign (chi stellarator-odd like phi). Every iterate is exactly harmonic.
3. Fit to DESC B (least squares), and the Neumann vacuum field of the DESC boundary (B.n=0), error vs #sources.
4. Minimise nu (point-wise normalised det) over points with rho <= rho_max, LM over c, track Killing defect
   and |B| variation. Floor table vs (#sources, rho_max). QA first, then QH.

## Done
- `desc_export.py` (copy of ORCH/lead1, changed): precise_QA.npz / precise_QH.npz, B at 400 pts per shell rho=.1..1
  (half period), boundary/axis Fourier data. Needs SW_MEM_GB=6 (segfaults at 3 GB), 6 s each.
- `vac.py`: basis (point charges on the outward-offset DESC boundary, NFP + stellarator images), analytic jets of
  1/r to order 4 (checked vs autodiff 6e-14, traceless), phi jets, nu from a 4-jet (checked vs direct autodiff 2e-13).
  `check_vac.py`: boundary eval matches DESC to 1e-15.
- `fit_desc.py`: volume LSQ fit to DESC B. QA, offset 0.18, 24x16 or 32x20 sources: fresh rms rel error
  1.6e-5 (rho<=.6), 4e-5 (rho .8), 3e-4..7e-4 (rho 1). Saturates at ~1.5e-5 = DESC's own non-vacuum error.
  Grid rule: source spacing must be < offset (QA cross-section is very elongated at zeta=0: height .76, width .18).
  Neumann solve (B.n=0 on DESC boundary) only 1e-4 so far: had fewer boundary collocation points than unknowns (fix).
- KEY FACT: nu needs the 4-jet of the potential; between two equally good fits (1e-5 in B) the jets differ by
  1e-5, 3e-4, 4e-3, 3e-2 at orders 1-4, and rms nu of the fitted precise QA field is 0.22..0.5 depending on the fit
  (generic non-symmetric fields: 0.1-0.4). So nu of 'precise QA' cannot be read off a fit to DESC data: it is
  dominated by fit noise in the 4th-order jet. Consequence: optimise in a truncated smooth basis (SVD modes),
  start = DESC fit in that basis, report nu on fresh points.
- `opt_nu.py` (first try, superseded): start = K-mode fit of DESC data (K=60: fit err 3e-3, too coarse), no anchor:
  nu -> 2e-3..8e-3 but the field moves 30-60% (slides to unrelated fields). With anchor lam: nu stuck 0.1-0.3. Dead
  as a method (start not accurate enough). Data in opt_precise_QA.jsonl.
- `neumann.py`: exact vacuum field of the DESC boundary (B.n=0 by collocation, 9x oversampled, G=1). QA, offset .18:
  Ns 384/640/1040/1536 -> max B.n/|B| 1e-3/1e-4/1e-5/1e-6 (geometric); 4th-order jets converge (change 4e-3 at
  the last step); differs from DESC's B by 2.5e-5 rms, 1.2e-4 max (DESC's own error).
  **Baseline (converged): rms nu = 3.1e-2, 1.7e-2, 6.5e-2 at rho = .2, .5, .8** (generic fields 0.1-0.5).
  Files neu_precise_QA_{nt}x{nz}_o0.18.npz (G, c, ys). Killing defect of this field 4.1e-2.
- `opt2.py` (main): start = Neumann field (1040 sources), + K SVD field modes, LM on rms nu in rho<=rho_max
  (300 pts/shell train, 300 fresh), anchor lam*rms(dB/|B|), lam lowered 1e3->1 with warm start.
  QA K=100 rho_max=.5: nu fresh 2.6e-2 -> 1.2e-2 (dB 1.5e-5), 5.3e-3 (6e-5), 2.9e-3 (2.3e-4), 2.4e-3 (dB 8e-4).
  Fresh = train (no overfit), Killing defect constant 0.041. Log: opt2_precise_QA.jsonl.
- scan1 (`scan1.sh` -> scan1_QA.txt; 300 pts/shell train+fresh; LM capped at 30 nfev per lam, NOT converged):
  rms nu fresh at the last anchor lam=0.1 (field change dB in brackets):
    rho_max .5: K=50 4.3e-3 (2.6e-3) | K=100 2.4e-3 (8e-4, lam=1) | K=200 8.1e-4 (5e-3) | K=400 1.7e-3 overfit (train 3.5e-4)
    K=200: rho_max .3 2.8e-4 (2e-3) | .5 8.1e-4 | .7 3.4e-3 (1.6e-2) | 1.0 2.6e-2 (7e-2; edge shells .07-.18)
  At fixed dB~1e-3 (rho_max .5): K 50/100/200 -> 4.3e-3/2.4e-3/1.4e-3 (~K^-0.8, no floor yet, not geometric).
  Killing defect stays .040-.055 throughout: no sliding to symmetry. Overfitting (fresh/train 1.5-5) at K>=400
  or rho_max>=.7 -> need more points. NEXT: export 1500 pts/shell, rerun with 600/shell, more nfev, lam->0.01.
- `fl_spectrum.py` (secondary check, validated): vacuum => Boozer phi_B = Phi/G; trace lines in phi_B (RK4, 128
  steps/period, 100 transits), fit |B| = sum |b_mn| cos((m iota - n NFP) phi_B + ph), iota refined to 1e-8.
  Neumann QA field: iota .4203/.4202/.4200, breaking max/B00 = 6.8e-5 (0,2) / 2.75e-5 (1,1) / 5.7e-5 (1,1) at
  rho .2/.5/.8 (DESC's own: 2.7e-5 at .5: agrees); fit residual 3e-7. So nu/breaking ~ 500-1000.
- scan2 (`scan2.sh` -> scan2_QA.txt; 600+600 pts/shell, rho_max .5, LM 40 nfev/lam), rms nu train/fresh:
    lam:        1e1 (dB 2.2e-4)   1 (dB 8e-4)       .1 (dB 4e-3)      .01 (dB 2.7e-2)
    K=100   2.5e-3/2.7e-3     2.1e-3/2.2e-3     1.8e-3/1.9e-3     1.8e-3/1.9e-3 (converged: K-floor)
    K=200   1.5e-3/2.0e-3     9.8e-4/1.3e-3     6.6e-4/8.2e-4     4.6e-4/5.5e-4
    K=400   1.3e-3/2.4e-3     8.4e-4/1.6e-3     4.7e-4/8.0e-4     2.4e-4/4.2e-4
  => at fixed field change the gain from K=200 to 400 is small (15-30% train, none fresh): floor-like at
  ~8e-4 (dB 1e-3) / ~5e-4 (dB 4e-3) in rho<=.5; nu keeps falling only as the field moves further (dB 3%).
  nu is largest on the outermost shell of the region (1e-3 vs 1e-4 at rho .1). K=600: train 7.5e-4 (lam 1),
  fresh 2.1e-3 (overfit).
- **nu is the wrong objective** (spec_QA_opt.txt, nu_compare.py, local_weak_qs.md): Boozer breaking of the
  nu-optimised fields (K200 lam1 / lam.1 / K400 lam.1) at rho .2: 2.6e-5/1.2e-5/1.3e-5 (start 6.8e-5), at rho .5:
  1.4e-4/2.3e-4/1.2e-4 (start 2.75e-5). Breaking moves into near-resonant modes (4,1) omega -.33, (3,1) -.75.
  All normalisations of nu (pointwise rms, median, shell-normalised) agree that nu fell 10-30x. Reason: local
  weak QS <=> |B| = f(psi, t + K(psi, alpha)) in Clebsch-time coords (proof in local_weak_qs.md); only
  periodicity on irrational tori forces K linear, with small divisors omega_mn. At dB 3% (lam .01) the field
  degrades (fit residual 4e-5, breaking 7.6e-4).

## Dead ends
- nu (surface-free test) as an optimisation objective for the floor: it is nearly blind to near-resonant
  breaking (local_weak_qs.md); its floor (K x rho_max tables above) is not a QS floor. Keep nu only as an
  exactness check at the very end (with fl_spectrum), never as the objective.
- Fitting DESC volume data and differentiating it: 4-jets carry fit noise (3%); use the Neumann field.

## How to continue (for a fresh agent)
- Data: precise_QA.npz / precise_QH.npz (desc_export.py, needs SW_VENV=desc SW_MEM_GB=6).
- Start fields: neu_precise_QA_40x26_o0.18.npz (exact vacuum field of the DESC boundary, G=1);
  QH: neumann.py precise_QH 0.12 32,16 40,20 48,24 -> neu_precise_QH_48x24_o0.12.npz.
- Optimiser: BOZ_MU0=1e-5 SW_MEM_GB=5 swarm/sw run L1 swarm/L1/boz_opt.py NAME NEU K "s1,s2,s3" 30 "1e-3" 8 NHEL TAG
  (s = fraction of the midplane minor radius at phi=0; ~90 s per iteration at K=200, 3 lines).
- Validation: swarm/sw run L1 swarm/L1/fl_spectrum.py NAME FILE "0.1,0.2,..." 60 [nhel|9=auto].

- `boz_opt.py` (main tool from 11-14 01:10): minimise Boozer breaking directly. One line per shell traced in
  phi_B = Phi/G with the tangent-linear model in the K modes (JAX lax.scan, hand-coded dB, A1 V), samples
  s=|B|(phi_B); residual = windowed part of s outside span{cos/sin(m(iota - nhel NFP) phi_B), m<=8} (iota
  re-optimised, envelope theorem), / (mean|B| * norm(window)); anchor lam*rms(dB/|B|) on volume pts; LM by hand.
  Start (Neumann QA): rms breaking per line 5.7e-5 (rho .2), 3.0e-5 (rho .5). lam=100 does not move: scale
  lam ~ 1e-1..1e-3. Start points: outboard midplane at phi=0, R = R_axis + s (R_bdy - R_axis) (s ~ rho).
  QA K=100, lines s=.2/.35/.5, 30 transits (boz_QA_K100.txt): rms breaking 5.6e-5/4.4e-5/2.4e-5 ->
  (lam .1) 1.6e-5/9.2e-6/1.9e-5 at dB 8e-5 -> (lam 1e-3) 1.5e-5/7.8e-6/1.9e-5 at dB 9e-5: K=100 floor.
  Validation on independent lines (DESC shell points, 60 transits; spec_boz_QA_K100.txt), max mode/B00:
  rho .1/.2/.3/.4/.5/.6 = 2.3e-5/1.8e-5/1.0e-5/5.5e-6/1.3e-5/2.7e-5 (start: 6.8e-5 at .2, 2.75e-5 at .5).
  Dominant residual: (0,2) omega=-4, i.e. B on axis varying as cos(4 phi), ~1e-5..2e-5 at all rho.
  K=200 (boz_QA_K200.txt): 1.46e-5/7.9e-6/1.87e-5 at dB 9.3e-5 (lam 1e-2) = same as K=100: floor in K at
  K>=100; anchor not binding (lam*dB = 1e-6 << breaking); progress after the first LM step ~2%/iteration.
  K=400 cancelled (K=100 and 200 agree). Validation of K=200 field on independent lines identical to K=100:
  (0,2) 2.2e-5 (rho .1), 1.0e-5 (.3), 1.3e-5 (.5): the on-axis B variation cos(4 phi) is NOT removed.
  boz_opt.py now prints the linear-model floor at the start (rank, best residual within range(J)).
  KEY: the 1-2e-5 'floor' is an optimiser artefact (LM damping 1e-2*tr/K): linear model at the start
  (lines .1/.2/.3, K=200) reaches residual 3.4e-5 / 4.6e-6 / 1.6e-6 (of 9.6e-5) using singular directions
  above 1e-2 / 1e-4 / 1e-6 of the largest (rank 52/154/200). Ill-conditioned, not obstructed at first order.
  scan6 _in (boz_QA_K200_in.txt; lines s=.1/.2/.3, K=200, MU0 1e-5, lam 1e-3): rms breaking per line
  6.0e-5/5.6e-5/4.9e-5 -> 3.6e-6/2.6e-6/5.5e-6 (it 0, dB 2.4e-4) -> 1.12e-6/1.31e-6/1.59e-6 (it 7, dB 1.9e-3),
  converged (last 3 its flat): 40-50x below the precise-QA boundary field in s<=.3.
  Validation on independent lines (spec_boz_QA_K200_in.txt), max mode/B00: rho .1/.2/.3/.4 =
  9.8e-7/1.2e-6/1.3e-6/4.2e-6 (start 6.8e-5 at .2); residual mode (1,2) omega -3.58; rho .4 is outside.
  scan6 _mid (lines s=.2/.35/.5, boz_QA_K200_mid.txt): 5.6e-5/4.4e-5/2.4e-5 -> 2.11e-6/3.15e-6/3.46e-6
  at dB 6.0e-3 (it 7; it 6->7 <1%: nearly converged).
  scan6 _out (lines s=.3/.55/.8, boz_QA_K200_out.txt): 4.9e-5/1.5e-5/7.4e-5 -> 1.70e-6/6.77e-6/5.90e-6 at
  dB 1.4e-2 (it 7; still falling 2-8%/it at the end).
  RADIUS TABLE (QA, K=200, rms breaking per line after 8 LM its):
    s<=.3: 1.1e-6 (.1) 1.3e-6 (.2) 1.6e-6 (.3)            dB 0.19%
    s<=.5: 2.1e-6 (.2) 3.2e-6 (.35) 3.5e-6 (.5)           dB 0.6%
    s<=.8: 1.7e-6 (.3) 6.8e-6 (.55) 5.9e-6 (.8)           dB 1.4%
  i.e. 20-50x below precise QA everywhere; mild growth with radius (~s^1..1.5), no steep power law.
- QH start (neu_QH.txt, spec_QH_start.txt): Neumann 48x24 sources offset .12, B.n 1.6e-6, vs DESC 1.1e-4 rms;
  nu rho .2/.5/.8 = 5.4e-3/3.2e-3/1.6e-2 (smaller than QA although breaking is larger: nu is no proxy);
  helicity n=m (nhel 1), iota 1.257; breaking max/B00 4.1e-4 (rho .2, on-axis (0,1)), 2.6e-4 (.5, (2,0)),
  3.0e-4 (.8). QH boz K=200 lines .2/.35/.5 running (boz_QH_K200_mid.txt, ~4x slower than QA). boz_opt.py now restarts from BOZ_INIT=<npz> (same K).
  Queued scan7.sh (after scan6): same region, K=100 and K=400 -> boz_QA_K100_in.txt, boz_QA_K400_in.txt.
  scan4/scan5 killed. Running scan6.sh: BOZ_MU0=1e-5, lam 1e-3, 8 its, K=200, lines .1/.2/.3 (_in),
  .2/.35/.5 (_mid), .3/.55/.8 (_out); then QH Neumann + spectrum (auto helicity) + boz _mid.
