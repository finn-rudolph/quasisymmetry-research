# M13 notes (QA / QH Boozer-breaking floor against the radius rho_max; continues M5)

Status 11-14 15:00: chain3.sh running (W075 to stall, K=400 at .075 and .15, then rho_max .0375). M5's QH H1 ends ~15:55: validate it then.

## SUMMARY (read first; numerical, float64, CLAIM level)
(nothing yet)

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

## Plan
1. Warm start from B2_end with lines at rho_max = .15 (.025,...,.15): does F drop by 8 (k=3), 16 (k=4) or more?
   Check first that NSTEP 128 resolves the smaller values (vs 256).
2. Clean starts from the Neumann field at rho_max = .15, .3, .5 (.6), same K = 200; stall level + profile; fit F.
3. QH: validate H1 when it ends (~16:00), quadsub at its stall, same radius test.
4. Weighted objective rho^-k if the scan is ambiguous.
