# Lean proof lane M243 · Transverse differentiation of the core trace identity

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M243`. Keep the vacuum project intact.

## Assignment

Prove the remaining geometric identities for
[09](../../lean-pressure/statements/ZeroHessianMoments.md).
Read [M230](../M230/result.md#reusable-field-identities-for-the-two-moment-equations),
[M216](../M216/REVIEW.md) on the two open moment equations and
X156/moments (2)–(8), its review and the Q5 moment check.
Use the exact hypotheses of `first_moment` and `second_moment`
in `QS/Proofs/ZeroMomentPhysics.lean`.

Target part (b) at the end of the cited section in M230. Prove the two
evaluations, keeping track of equilibrium, orientation, variable frame
and the second and third spatial derivatives. State the results so the
final moment proofs can use M230's identities and M242's quartic input.
Give precise uses of each lemma and the outstanding steps. Use only
new modules prefixed `QS/Proofs/MomentTransverse`.
Leave the two consumers and the existing proofs unchanged.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M243 check.sh`, commit named
files and use `swarm/sw sync M243` for the lane files.

## Setup

Opus xhigh, 14-15, 4 GB, worktree `~/Code/mhd_wt/M243`. Time limit
5 hours from 2026-12-14 16:39 EST.
