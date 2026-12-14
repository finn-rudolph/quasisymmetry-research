# Lean proof lane M232 · The binormal kernel with mixed cubic

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M232`. Keep the vacuum project intact.

## Assignment

Prove [14](../../lean-pressure/statements/BinormalMixedRigidity.md),
`QS.BinormalMixedRigidity.proof` in `QS/Proofs/BinormalMixedRigidity.lean`.
Use [the source audit](../X177/result.md#14--mixed-cubic),
[X177's review](../X177/REVIEW.md) and the sources at the top of 14.
See M226 and the tests in `QS/Tests/RankOneInterfaces.lean` for the use of 14.

Prove the local statement on an arbitrary connected open interval.
Preserve the equality case of the quartic inequality. Keep the
undivided equations at the zero state and account for the pivots
on the moving arc. Use X157's projection, surface and curve steps.
Check the precise local scope used in 16.

Use new helper modules prefixed `RankMixed`. Prove as much
of the argument as possible. If larger steps remain, give their exact
hypotheses and references for a follow-up. Identify any exact computation
needed and how the inputs are obtained. Save the witness for its own lane.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M232 check.sh`, commit named
files and use `swarm/sw sync M232` for the lane files.

## Setup

Opus xhigh, 4-7, 4 GB, worktree `~/Code/mhd_wt/M232`. Time limit
5 hours from 2026-12-14 14:02 EST.
