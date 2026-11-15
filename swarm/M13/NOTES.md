# M13 notes (QA / QH Boozer-breaking floor against the radius rho_max; continues M5)

Status 11-14 20:15: HANDED BACK. QA answered (result.md). QH partial (SUMMARY 5). No jobs running.

## SUMMARY (read first; numerical, float64, CLAIM level; details and table in result.md)
1. QA floor vs rho_max (warm-start continuation from M5's B2, K 200, 6 axis-relative lines, each run to a stall):
   F(.3) 2.47e-7, F(.15) 1.854e-8, F(.075) 1.262e-9, F(.0375) 1.054e-10 (total over 6 lines). Every optimum
   validated on 7-18 independent axis-relative lines at 2x the optimisation NSTEP (spec3.py).
2. The optima are RESCALED COPIES (mscale.py, matched x = rho/rho_max): m = 0, 2, 4 scale as rho_max^(3.8..4.2)
   over .3 -> .0375; m = 1 as rho_max^(3.8..4.1) for .15 -> .075 but exactly rho_max^(2.9..3.1) at every x for
   .075 -> .0375. => near-axis (Garren-Boozer type) obstruction: FOURTH order (~3e-5 rho^4 per line, m = 0,2,4)
   dominates for rho_max >= .05; a small THIRD-order m = 1 term (~8e-7 rho^3) takes over below rho ~ .03.
   Not a representation floor (K 400: -4% at .3, -11% at .075), not a fixed-level optimiser floor (F falls
   2300x from .3 to .0375). The edge residual of every optimum is (4,4),(4,2).
3. Measurement: each optimiser cancels its own RK4 error, an order-0 (on-axis) bias (~4e-10 in (0,1) at NSTEP 256,
   measured): validate at >= 2x NSTEP; compare per m.
4. One basin only: a clean start at rho_max .15 from the precise-QA field (C15) is still descending after 80 its
   (2.9e-7, 0.35% field change), so basin independence is not shown.
5. QH: M5's H1 (rho <= .5) validated on 7 independent lines (rms <= 2.1e-5 for rho <= .45; start 2-4e-4), far
   from a floor. Warm starts (not stalled, lin-floor ratios .2-.26, ~0.7%/step): rho_max .125 (QW125, 7 its):
   total 4.7e-7; rho_max .0625 (QW0625, 3 its): 5.9e-8; ratio 7.95 (k ~ 3.0 at comparable stages). QW125
   validated (spec_QW125.jsonl): rms 0.9-2.9e-7 inside, 4.75e-7 at .125, residual m=1 (orders 1, 3) and, at the
   edge, m=3 (2.9e-7 at .125, i.e. ~1.5e-4 rho^3): ODD orders, unlike QA. Tentative reading: QH carries a much
   larger third-order (GB) breaking than QA (~200x per rho^3 in its own units); not converged, so not a floor.

## Status of jobs at hand-back
None running (chain6 stopped by hand after QW0625 it 2; its field QW0625_it2.npz). To resume QH:
BZ_RMAX=0.3 BZ_NSTEP=256 BZ_MAXSTEP=3e-3 SW_TIMEOUT=10800 SW_MEM_GB=6 swarm/sw run M13 swarm/M13/boz3.py precise_QH
swarm/M13/neu_precise_QH_48x24_o0.12.npz swarm/M13/QW0625_it2.npz 200 0.0104167,0.0208333,0.03125,0.0416667,
0.0520833,0.0625 20 1 0 40 _QW0625b   (and the same from QW125_end.npz with rho .0208..125, NSTEP 192); stop with
stallwait.sh (< 1% over 4 its); validate with spec3.py at 2x NSTEP (nhel 1, M N = 8 8); compare with mscale.py.

## Next steps (suggested)
1. QH to stalls at rho_max .125 / .0625 (hours each) and per-m scaling: is QH's floor third order?
2. QA basin: continue the clean start C15 (bz3_precise_QA_K200_C15.npz, 80 its, 2.9e-7) or start from L1's other
   fields at rho_max .075; compare c4 (and c3) with this family.
3. QA third-order term: rho_max .01875 (NSTEP 1024, validate at 2048) to confirm m1 ~ rho^3 with the same c3.

## Setup (copied from swarm/M5, read-only there)
- `vac.py` (load() looks in swarm/M13, swarm/M5, swarm/L1; DESC data precise_QA/QH.npz read from swarm/L1),
  `axis.py`, `boz3.py` (default output dir swarm/M13), `spec2.py`, `quadsub.py` (execs swarm/M13/boz3.py),
  `profile.py`.
- Starting fields: `neu_precise_QA_40x26_o0.18.npz` (Neumann field of precise QA = the precise-QA vacuum field),
  `neu_precise_QH_48x24_o0.12.npz`, `B2_end.npz` (M5's QA rho<=.3 optimum, total 2.47e-7, validated).
- Commands (QA): `SW_MEM_GB=4 swarm/sw run M13 swarm/M13/boz3.py precise_QA swarm/M13/neu_precise_QA_40x26_o0.18.npz
  START K "rho1,..,rho6" 30 0 0 ITERS TAG` (lines at rho_i Delta from the actual axis; env BZ_NSTEP, BZ_MAXSTEP).

## Reading of M5's B2 profile (val_axis.jsonl entry 1, profile.py), 13:20
Inside the optimised region (rho <= .3) the residual is dominated by m = 0 modes (0,1),(0,2),(0,4) at 3e-9..7e-8
that CHANGE SIGN across rho (zeros near rho ~ .125 and ~ .275): an equioscillating least-squares residual in which
low-order content (r^0, r^2) is balanced against higher-order content over the sampled radii. Outside (rho .35-.5)
every mode grows with local powers p ~ 5-10. So "flat in rho" is what a volume least-squares optimum looks like
whatever the obstruction; it is not by itself evidence against a near-axis obstruction. The decisive quantity is
the scaling of the floor F(rho_max): an obstruction at order k gives F ~ rho_max^k (all terms scale homogeneously
under r -> lam r when the compensating lower-order coefficients scale as lam^(k-j)); uncontrolled high-order
content gives a much steeper law (p ~ 6-10 as seen outside), an optimiser/representation limit a flat one.

## Runs
- W15 (bz3_QA_W15.txt): warm start from B2_end, lines rho = .025..15 (6), K 200, NSTEP 192 (NSTEP check at B2:
  128 vs 256 differ by ~1.5e-9 per line, 192 vs 256 by ~2e-10). Start total 1.8e-7 (per line 6-9e-8);
  ONE LM step (|da| 1.1e-4) -> total 1.99e-8 (per line 4.7e-9..1.3e-8; lin floor 1.5e-8). Crashed in it 1
  (allocation failure at SW_MEM_GB=4 with NSTEP 192): restarted from its it-0 field as W15b with SW_MEM_GB=6.
- W15b (bz3_QA_W15b.txt): 1.994e-8 -> 1.932e-8 -> 1.905e-8 (it 1), slow phase (1.4-3%/step, lin floor 1.42e-8),
  per line 4.3e-9..1.28e-8 (outermost largest). So far F(.15)/F(.3) ~ 1/13 (k ~ 3.7); stall level pending.
- spec3 of B2 (signed cosine amplitudes, 60 transits, NSTEP 256; sine parts 1e-11 as stellarator symmetry
  requires): at rho .01-.05 the residual is ON-AXIS variation, (0,1) +6.8e-8, (0,2) -7.3e-8, (0,3) +5.9e-8,
  (0,4) -6.7e-8 (rms 1.3e-7, order r^0, removable in near-axis theory), changing sign by rho ~ .15. First run hit
  the 900 s limit after 9 lines (fits slow under core sharing; iota polish now parabolic); outer lines rerun
  (spec_B2b.txt/.jsonl); inner lines to be rerun into a jsonl.

- W15b continued: it 2 1.888e-8, it 3 1.876e-8, it 4 1.868e-8 (0.4-0.9%/step, lin floor 1.37e-8 = 0.73 x, as at
  B2's stall 0.67 x): F(.15) ~ 1.85e-8 vs F(.3) = 2.47e-7 (B2, K 200): ratio 1/13.4, k_eff = 3.75.
  F/rho^4 = 3.05e-5 (.3), 3.65e-5 (.15); F/rho^3 = 9.1e-6, 5.5e-6. Pure k=4 predicts F(.075) ~ 1.15e-9, a mix
  A rho^3 + B rho^4 through both points (A 1.8e-6, B 2.4e-5) ~ 1.5e-9; pure k=3 ~ 2.3e-9.
- radfit.py on B2's signed spectrum (18 lines .01-.5, 5 powers per mode): fit residual <= 6e-9 but the
  per-order terms at rho=.3 (order 2-5: 2-4e-6) are 10-30x the residual: strong cancellation between orders,
  so the Taylor coefficients of one optimum are not a usable obstruction measure (ill-conditioned). Use F(rho_max).
- chain1.sh: stallwait W15b (< 2% over 4 its, max 15) -> W075 (warm from W15b end, lines .0125..075, NSTEP 256).

- W15b stopped (stallwait) at it 6: total 1.854e-8, per line 5.7/4.0/5.4/7.7/7.0/12.6e-9, lin floor 1.35e-8;
  field W15b_end.npz. Per-line SHAPE equals B2's at the same relative radii (normalised by the total:
  W15b .31 .22 .29 .41 .38 .68 vs B2 .33 .24 .29 .38 .36 .69): self-similar stall profile, scaled by 13.4.
  VALIDATED (spec3, 60 transits, NSTEP 256, independent lines, spec_W15b.jsonl): rms breaking 9.6e-9 (.0125),
  6.9e-9 (.0375), 5.8e-9 (.0625), 9.1e-9 (.0875), 1.0e-8 (.1125), 9.5e-9 (.1375), 1.7e-8 (.15); outside 5.6e-8
  (.175), 1.3e-7 (.2), 4.4e-7 (.25) (local powers 7.6, 6.3, 5.5). Inner content m=0 (on-axis, (0,1) +5.8e-9),
  at the edge m=4,5 ((4,4) +4.1e-9, (5,-3) -3.6e-9 at .1375).
- W075 (bz3_QA_W075.txt, warm from W15b end, lines .0125..075, NSTEP 256, BZ_RMAX=.3 needed: no DESC shell
  below .1): start total 1.3e-8 -> it 0: 1.90e-9 (per line 3.7e-10..1.1e-9, lin floor 1.21e-9).
  F(.15)/F(.075) <= 9.8 so far (k_eff <= 3.3): the effective exponent DEcreases towards the axis (3.75 -> 3.3).
  Caveat: RK4 error at NSTEP 256 ~1e-10 per line (10-25% of these values): validate at NSTEP 512.

- W075 continued: it 1 1.674e-9, it 2 1.664e-9, it 3 1.639e-9, it 4 1.624e-9 (~1%/step, lin floor 1.19e-9 =
  .73 x). Per-line shape (.23 .22 .32 .42 .42 .66 at it 4) again close to B2/W15b. With F(.075) = 1.62e-9:
  F(.15)/F(.075) = 11.4 (k 3.5), F(.3)/F(.15) = 13.3 (k 3.74), F(.3)/F(.075) = 152 (k 3.62).
  Two-term fit F = A rho^3 + B rho^4 through (.075, .15): A 2.4e-6, B 2.1e-5; predicts F(.3) = 2.3e-7 (obs
  2.47e-7, 6%): cubic dominates for rho < A/B ~ .11. A pure rho^3 + rho^5 fit misses .3 by 30%.
  Caveat (stall levels): B2 stalled hard (rate < 0.05%/step from it 52 on, lin-floor ratio .67-.73 when the
  rate collapsed, M5 log); W15b/W075 sit at ratio .73 but still creep 0.4-1%/step; a 20% lower true stall at
  .075 would move k(.15->.075) from 3.5 to 3.8. Hence chain3.sh: same K=400 continuation at .075 and .15 as M5
  did at .3 (2.47e-7 -> 2.37e-7), then rho_max = .0375 (K 200, NSTEP 512) from the W075 end.

- (pause of all lanes ~15:10-18:05; chain5.sh kept running.)
- W075 final (K 200): stalled at it 26 (< 0.9% over 4 its): total 1.262e-9, per line 4.1/2.8/3.6/5.1/4.5/8.7e-10,
  lin floor 1.11e-9 (.88 x). Field W075_end.npz. So W075 fell another 22% after it 4: stall levels need long runs.
- W075K4 (K=400 continuation from W075_end, NSTEP 256): 1.262e-9 -> 1.121e-9 in 9 its (-11%), stalled (< .9% over 3
  its); its linear floor 2.6e-10 (K 400 adds linear directions, curvature blocks them, exactly as M5 at .3: -4%).
- C15 CLEAN start (Neumann field, lines .025..15, K 200, NSTEP 192, 80 its): 1.5e-4 -> 1.82e-6 in ONE step, then a
  slow descent 5.4e-7 (it 10), 4.3e-7 (20), 3.6e-7 (44), 2.89e-7 (79), ~0.5%/step, lin-floor ratio .07-.08 (active
  descent, not a stall), field change only 0.35% (the warm family sits at 1.05%). Not converged: the clean path
  crawls along the same kind of ill-conditioned valley as M5's A/B series; it says nothing yet about another basin.
- W0375 (warm from W075_end, lines .00625..0375, K 200, NSTEP 512): 1.38e-9 -> 1.42e-10 (it 1) -> 1.343e-10 (it 6),
  ~0.7%/step, lin floor 9.8e-11 (.73 x); running (chain5 last step, max 40 its).
- Floors so far (K 200; total over the 6 lines): .3 2.47e-7 | .15 1.854e-8 (stopped at .4%/step) | .075 1.262e-9 |
  .0375 <= 1.34e-10 (running). Local exponents 3.74 | 3.88 | <= 3.23 (prelim.); overall .3 -> .0375: 3.62.
  Two-term fit A rho^3 + B rho^4 through .075/.15: A 4.9e-7, B 3.3e-5, predicts .0375: 9.2e-11 (pure rho^4: 7.9e-11),
  .3: 2.8e-7 (obs 2.47e-7). W0375's stall value decides between them (needs NSTEP >= 768 validation, RK4 err ~6e-12).
- W075 validation (spec3, it-7 field, NSTEP 512, 40 transits, 11 independent lines; spec_W075.jsonl): rms 5.9e-10..
  8.9e-10 inside, 1.42e-9 at .075; outside 4.1e-9 (.0875), 9.2e-9 (.1), 2.9e-8 (.125), 7.1e-8 (.15) (local powers
  6.9, 6.0, 5.2, 4.8). Content: inner m=0 ((0,1)), middle m=1,2 ((1,-2),(2,+-2)), EDGE m=4 ((4,4),(4,2),(4,1)).
  The same m=4 modes (4,4),(4,2) sit at the edge of all three optima (B2 .275, W15b .1375-.15, W075 .069-.075);
  m=3 never appears among the top modes. m=4 starts at order rho^4 (cannot be compensated by lower orders): the
  residual looks like a FOURTH-order near-axis obstruction (as M3/M10 found for order 4, third order solvable), with
  lower orders (m=0,1,2) spent on compensation inside.
- QH: M5's H1 finished 40 its at 16:06: total 3.17e-5 (start ~8e-4), per line 4.4e-6 (.05) .. 2.3e-5 (.5), field
  change 2.7%, lin-floor ratio .46, still ~1%/step: no floor reached. Copied to QH_H1_end.npz; validation running
  (spec_QH_H1.txt, independent lines .025..55, nhel 1, M=N=8).

- QH H1 VALIDATED (spec3, nhel 1, M=N=8, 40 transits, NSTEP 192, 7 independent lines, spec_QH_H1.jsonl): rms
  breaking 5.3e-6 (.025), 7.5e-6 (.075), 1.2e-5 (.15), 1.6e-5 (.25), 1.8e-5 (.35), 2.1e-5 (.45); outside 6.3e-5
  (.55). No overfitting; ~15-50x below the precise-QH vacuum field (2.3-3.7e-4). Near the axis the residual is
  still m=0 ((0,1) -4.0e-6, (0,3)) and m=1 ((1,-1),(1,0)): removable low-order content, H1 is far from a floor.
- Per-m scaling collapse (mscale.py, spec3 data at matched x = rho/rho_max): W15b/W075 exponents per m:
  m0 3.2-3.9, m1 3.4-3.7, m2 3.7-4.0, m3 3.4-4.5, m4 3.3-3.7, m5 4.8, m6 5.2 (total 3.3-3.8 inside, 3.8-4.0
  outside up to x=2); B2/W15b: m0 3.5-3.8, m1 4.0-4.8, m2 3.6-4.1, m3 3.8-4.3, m4 3.3-4.7 (total 3.7-3.9 inside,
  3.8-4.1 outside). Every m <= 4 scales with ~rho_max^(3.5-4) at fixed x, inside AND outside the optimised
  region: the optimum is a rescaled copy (near-axis homogeneity), not a fixed-level floor. m=4 (order >= 4)
  scales with 3.3-3.7 < 4: the optimiser lets its order-4 coefficient grow ~1.4x per halving.
- FINAL W075 field (it 26) validated (spec_W075end.jsonl, NSTEP 512, 40 transits, 11 independent lines): rms
  breaking 5.6e-10..9.0e-10 inside, 1.34e-9 at .075 (max |sin| 4e-12, fit res <= 3e-10 except one line); outside
  4.0e-9 (.0875), 8.9e-9 (.1), 2.9e-8 (.125), 6.9e-8 (.15). Edge content again (4,4),(4,2),(5,-4).
  KEY: per-m scaling W15b -> W075_end at matched x (mscale.py): m1 3.8-4.1, m2 3.8-4.0, m3 4.0-4.2, m4 3.7-4.2,
  m5 4.0 at EVERY x from .08 to 1.17; only m0 is lower (3.1-4.0; 2.2 at a zero crossing). So every m >= 1 scales
  as rho_max^4.0 (+-0.2): the optimum is a rescaled copy with exponent 4 = a FOURTH-ORDER near-axis
  obstruction; m1/m3 (where a third-order obstruction would sit) scale with 4, not 3. The lower total exponent
  (3.3-3.9) comes from m=0 = on-axis/order-0 compensation content, which is at the RK4 level of the W075
  optimisation (NSTEP 256: ~1e-10, i.e. 10-20% of its inner values): the optimiser cancels the integration
  error with true m=0 content (to be checked on W0375, optimised at NSTEP 512).
- RK4 artefact CONFIRMED (spec_W075end_n256.jsonl): the same W075_end field measured at NSTEP 256 (its optimisation
  step) instead of 512 shows (0,1) +3.8e-10 instead of +8.0e-10 at rho .006, rms 6.3e-10 instead of 9.0e-10: the
  integration error of NSTEP 256 is ~4e-10 in the on-axis (0,1) mode and the optimiser cancelled it with true m=0
  content. This bias is ORDER 0 (the same at all small rho, independent of rho_max), so it lowers the total-F
  exponent at small rho_max; scaled as h^4 it is ~7e-9 (NSTEP 128, B2), ~1.3e-9 (192, W15b), ~2.6e-11 (512, W0375).
  The m >= 1 content is clean. Conclusion: use the per-m scaling (m >= 1), or validate at >= 2x the NSTEP.
- W0375 it-21 field (NOT yet stalled: 1.203e-10, run still -1.5%/step) validated at NSTEP 1024 (spec_W0375.jsonl;
  line .0156 has a bad fit, res 6e-9, ignore): rms 4.4-5.8e-11 inside, 1.0e-10 at .0375; outside 2.7e-10 (.044),
  5.8e-10 (.05), 1.8e-9 (.0625), 4.2e-9 (.075). Per-m scaling W075_end -> W0375(it21) at matched x: m0 4.0-4.1,
  m2 3.8-4.0, m5 4.8, m4 3.4-3.5, m3 3.0-4.8, but m1 3.0 at EVERY x (2.9-3.1 inside, 3.1-3.7 outside).
  So at the smallest radius the m=1 content scales like rho^3 (third order, compensated by rho^1 terms) while
  .15 -> .075 gave m1 3.8-4.1. Either W0375 has not converged its m=1 content yet, or a small third-order
  (GB) m=1 term takes over below rho ~ .05. To decide: re-validate at the W0375 stall.
- W0375 STALLED at it 38 (< 0.95% over 4 its): total 1.054e-10, lin floor 9.78e-11 (.93 x); W0375_end.npz.
  Validated at NSTEP 1024 (spec_W0375end.jsonl, 11 independent lines): rms 4.3-5.8e-11 inside, 9.4e-11 at .0375,
  outside 2.7e-10 (.044), 6.0e-10 (.05), 1.9e-9 (.0625). Per-m scaling W075_end -> W0375_end at matched x:
  m0 3.9-4.1, m2 3.9-4.2, m4 3.8-4.0, m5 4.4-4.5, m3 3.1-4.7, and m1 2.9-3.1 at EVERY x up to 1.33 (3.4-3.7 at
  x 1.67-2). So the m=1 cubic scaling is real at the stall: a THIRD-ORDER m=1 term (compensated by rho^1, same
  profile shape at both radii, ratio exactly 8) with a small coefficient: m1 at the edge ~4.1e-11 at rho .0375,
  i.e. c3 ~ 7.8e-7 rho^3, against the fourth-order content (m0, m2, m4 ~5e-11 at .0375: c4 ~ 2.5e-5 rho^4,
  3-4e-5 from the totals). Signed m=1 modes match one to one at matched x (x 8): (1,-2) +1.3e-10|+1.2e-10 (x .25),
  +1.7e-10|+1.5e-10 (.583), -2.5e-10|-2.3e-10 (1); (1,3), (1,2) likewise. Crossover rho* = c3/c4 ~ .03: fourth order dominates the floor for rho_max >= .05,
  the third-order (Garren-Boozer) m=1 term below. Consistent with .15 -> .075 m1 exponents 3.8-4.1 (mixture).
- QH QW125 (bz3_QH_W125.txt; warm from H1 end = QH_H1_end.npz, lines rho = .0208..125, K 200, NSTEP 192, 20
  transits, nhel 1, MAXSTEP 3e-3): start per line 3.7-7.4e-6 -> it 0: 1.1-3.5e-7 (total 5.45e-7, |da| 8.8e-4)
  -> it 1: 4.93e-7. QH near the axis was far from its floor in H1 (25x in one step).
- chain6.sh: W0375 to stall (< 1% over 4 its) -> QH warm start from H1 at rho_max .125 (NSTEP 192) -> QH .0625.

## Plan
1. Warm start from B2_end with lines at rho_max = .15 (.025,...,.15): does F drop by 8 (k=3), 16 (k=4) or more?
   Check first that NSTEP 128 resolves the smaller values (vs 256).
2. Clean starts from the Neumann field at rho_max = .15, .3, .5 (.6), same K = 200; stall level + profile; fit F.
3. QH: validate H1 when it ends (~16:00), quadsub at its stall, same radius test.
4. Weighted objective rho^-k if the scan is ambiguous.
