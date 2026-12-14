# Lean proof lane M229 · The second order bracket at rank zero

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M229`. Keep the vacuum project intact.

## Assignment

Continue [M216](../M216/REVIEW.md) on
[09](../../lean-pressure/statements/ZeroHessianMoments.md).
Prove `QS.ZeroMoment.bracket_second_order` in
`QS/Proofs/ZeroMomentPhysics.lean`. Read the alternative proof in
[M216's report](../M216/result.md) under lemma 2 and check it against the
review and [X156](../X156/moments.md). This includes the case of a
vanishing quartic. Keep the theorem and its consumers unchanged.

Use new modules prefixed `ZeroMomentBracket` for the steps of the
proof. Keep any reusable cross product and cubic estimates easy to use
in the later trace and moment proofs. Within ZeroMomentPhysics change
only what is needed for this theorem and its documentation.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M229 check.sh`, commit named
files and use `swarm/sw sync M229` for the lane files.

## Setup

Opus xhigh, 4-7, 4 GB, worktree `~/Code/mhd_wt/M229`. Time limit
5 hours from 2026-12-14 13:25 EST.
