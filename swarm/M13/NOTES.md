# M13 notes (QA / QH Boozer-breaking floor against the radius rho_max; continues M5)

Status 11-14 13:25: started. Setup done; first runs on QA (rho_max scan), M5's QH job H1 still on cores 0-3.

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

## Plan
1. Warm start from B2_end with lines at rho_max = .15 (.025,...,.15): does F drop by 8 (k=3), 16 (k=4) or more?
   Check first that NSTEP 128 resolves the smaller values (vs 256).
2. Clean starts from the Neumann field at rho_max = .15, .3, .5 (.6), same K = 200; stall level + profile; fit F.
3. QH: validate H1 when it ends (~16:00), quadsub at its stall, same radius test.
4. Weighted objective rho^-k if the scan is ambiguous.
