# Lean proof lane M233 · The binormal slice without the mixed cubic

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M233`. Keep the vacuum project intact.

## Assignment

Prove [15](../../lean-pressure/statements/BinormalSliceRigidity.md),
`QS.BinormalSliceRigidity.proof` in `QS/Proofs/BinormalSliceRigidity.lean`.
Use [the source audit](../X177/result.md#15--vanishing-mixed-cubic),
[X177's review](../X177/REVIEW.md) and the sources at the top of 15.
See M226 and the tests in `QS/Tests/RankOneInterfaces.lean` for the use of 15.

Keep both the periodic input in part one and the actual filling
in part two. Use X157/constant, X162/geometry and the X164 review,
including arbitrary constant pressure. Read the proofs of 10 before
reusing any of its algebra. The drift in 15 is different. Account for
the possibility of a flat minimum in the physical step.

Use new helper modules prefixed `RankSlice`. Prove as much
of the argument as possible. If larger steps remain, give their exact
hypotheses and references for a follow-up. Identify any exact computation
needed and how the inputs are obtained. Save the witness for its own lane.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M233 check.sh`, commit named
files and use `swarm/sw sync M233` for the lane files.

## Setup

Opus xhigh, 14-15, 4 GB, worktree `~/Code/mhd_wt/M233`. Time limit
5 hours from 2026-12-14 14:13 EST.
