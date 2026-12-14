# Lean proof lane M230 · The trace identity on the magnetic axis

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M230`. Keep the vacuum project intact.

## Assignment

Continue [M216](../M216/REVIEW.md) on
[09](../../lean-pressure/statements/ZeroHessianMoments.md).
Prove `QS.ZeroMoment.trace_core` in `QS/Proofs/ZeroMomentPhysics.lean`.
Read lemma 1 of [M216's report](../M216/result.md), the review,
[X156](../X156/moments.md) up to the moment equations and its review,
and the companion checks of Q5. The point is the trace identity on the
axis with the correct derivative, speed and normalization. No rigidity
in 10 or nonzero quartic may be assumed.

Use new modules prefixed `ZeroMomentTrace` for the steps of the proof.
Keep the field identities reusable in the two remaining moment equations
and give references in your report. Preserve the theorem and consumers.
Within ZeroMomentPhysics change only what is needed for this theorem
and its documentation.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M230 check.sh`, commit named
files and use `swarm/sw sync M230` for the lane files.

## Setup

Opus xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/M230`. Time limit
5 hours from 2026-12-14 14:29 EST.
