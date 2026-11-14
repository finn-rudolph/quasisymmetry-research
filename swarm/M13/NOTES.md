# M13 notes (QA / QH Boozer-breaking floor against the radius rho_max; continues M5)

Status 11-14 13:50: QA warm start rho_max=.15 (W15b) running; spec3 of B2 running. M5's QH H1 still on cores 0-3 (ends ~15:55).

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

## Plan
1. Warm start from B2_end with lines at rho_max = .15 (.025,...,.15): does F drop by 8 (k=3), 16 (k=4) or more?
   Check first that NSTEP 128 resolves the smaller values (vs 256).
2. Clean starts from the Neumann field at rho_max = .15, .3, .5 (.6), same K = 200; stall level + profile; fit F.
3. QH: validate H1 when it ends (~16:00), quadsub at its stall, same radius test.
4. Weighted objective rho^-k if the scan is ambiguous.
