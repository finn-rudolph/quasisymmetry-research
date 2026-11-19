Last updated 2026-11-19 00:30 by the orchestrator (Claude Opus 5.5)

# M45: the one-torus test (M28's G7): can a single flux torus and its first neighbourhood force symmetry? (round 8)

You are lane M45 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PROBLEM_STATEMENT.md`,
`rounds/R8/STATUS.md`, `KNOWLEDGE.md` (K1, K3, K4, K9, K14, K24, K34), and `PRIOR_ART.md` in this directory.

## Why this brief (re-targeted)

The first version of this brief (Boozer QS as a circle action) was judged not new by its prior-art check: the circle
action, the averaged metric, "u Killing iff the metric does not depend on the symmetry angle" and Fourier modes in that
angle are the project's normal form since round 1 (C6, P1, P2, C4, M28) and the published framework of Burby,
Kallinikos, MacKay (`refs/quasisymmetry_mathematics.tex`, `refs/generalized_grad_shafranov.tex`); its first test was
X25/X26's computation. Corrections that stand: at a regular axis the helicity M = 1, the action is free and the
fibration a product (no exceptional fibre); for QH (orbits linking the axis) "u Killing" cannot happen on compact
tori, so there the target is nonexistence; and circle actions exist for every equilibrium with nested tori, so any
mechanism must use quasisymmetry (invariance of g(B, B) and g(B, u)) and must FAIL on a known non-quasisymmetric exact
equilibrium (calibration, K24). The one global item that KNOWLEDGE K4 lists as untested is M28's G7.

## Question

M28 (`swarm/M28/NOTES.md`, G7, about l. 123-131 and its RESUME HERE item 2): on one flux torus the data are
X(theta, t) with (E1), (E2) (quasisymmetry on a single surface is flexible); the first-order neighbourhood of the torus
adds the compatibility condition (C2), and {(E1), (E2), (C2)} is a DETERMINED system for X(theta, t) on T^2 (profiles
b(t), P_psi(t), constants p', c'), characteristic along B; higher psi-derivatives overdetermine it. Does this system,
linearised at a symmetric torus, have only Killing (symmetric) solutions in each nonzero mode in theta?

## What to do

1. The one-hour gate: linearise {(E1), (E2), (C2)} at a Solov'ev torus (X25's family, c = 2), Fourier in theta, and
   compute the kernel for |k| = 2 and 3 by collocation in t on the torus lattice, exactly or at 30 digits. Calibrate
   the code on the symmetric (k = 0, Killing) directions first.
2. If the kernel lies inside the Killing fields for every k tested: state the one-torus rigidity conjecture precisely,
   test more k and another symmetric torus, check the calibration on a known non-quasisymmetric exact equilibrium, and
   push towards a proof (or the next-level obstruction).
3. If there is a non-Killing kernel (the checker expects this: X25 needed the axis, a mode being fixed by its value on
   the axis): arguments that use one torus and its first neighbourhood are dead at the linear level. Write that
   precisely as a KNOWLEDGE entry (which system, which torus, which modes, what the kernel is) and stop.

## Deliverable and stop

`swarm/M45/result.md` (and `theorem.md` if something is proved): the gate's outcome with evidence level and the
reproducing script. Stop after step 3, or after step 2 when the conjecture is either proved, refuted or stated with its
evidence, or when your context is nearly used up.

## Practical

Model: Fable, effort max. Cores 0-3; 3 GB per run; one heavy run at a time (four lanes share 15 GB).
