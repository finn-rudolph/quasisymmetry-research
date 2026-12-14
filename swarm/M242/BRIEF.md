# Lean proof lane M242 · Quartic forcing in both zero-rank moment equations

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M242`. Keep the vacuum project intact.

## Assignment

Prove the quartic forcing step for [09](../../lean-pressure/statements/ZeroHessianMoments.md).
Read [M230](../M230/result.md#reusable-field-identities-for-the-two-moment-equations),
[M216](../M216/REVIEW.md) on the two open moment equations, and
X156/moments through (8), its review and the Q5 moment check. Use
the exact hypotheses of `first_moment` and `second_moment` in
`QS/Proofs/ZeroMomentPhysics.lean`.

Target part (a) at the end of the cited section in M230. Supply the
two evaluations in a form immediately usable in the remaining moment
proofs. Keep all constants, the general change of frame and the
vanishing quartic. Give explicit theorem names and the substitution
into the trace identity in the report. M243 will target (b).
Use only new modules prefixed `QS/Proofs/MomentForcing`. Leave the
two consumers and the existing proofs unchanged.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M242 check.sh`, commit named
files and use `swarm/sw sync M242` for the lane files.

## Setup

Opus xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/M242`. Time limit
5 hours from 2026-12-14 16:37 EST.
