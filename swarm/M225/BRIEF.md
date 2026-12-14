# Lean proof lane M225 · The physical rank one disk

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M225`. Keep the vacuum project intact.

## Assignment

Prove [12](../../lean-pressure/statements/RankOneDisk.md),
`QS.RankOneDisk.proof` in `QS/Proofs/RankOneDisk.lean`. Start with
[the source map and normalization audit](../X177/result.md#12--geometry-normalizations-and-finite-equations),
[X177's review](../X177/REVIEW.md), [f5853066](../../knowledge/graph/f5853066.md),
X157/disk and its review, and the rank one inputs of X162 and X164.
Use the proved 06 and 07. Keep the actual disk, the changes of units,
both orientations and the residuals required in 13–15.

Aim at the complete physical implication. Separate reusable analytic
or geometric tools from the finite equations. Use new helper modules
prefixed `RankDisk`. If any exact calculation needs a certificate,
record the required inputs before engaging a separate lane. Leave
the 12 witness and the proofs of 13–16 to their own lanes.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M225 check.sh`, commit named
files and use `swarm/sw sync M225` for the lane files.

## Setup

Opus xhigh, 14-15, 4 GB, worktree `~/Code/mhd_wt/M225`. Time limit
5 hours from 2026-12-14 12:13 EST.
