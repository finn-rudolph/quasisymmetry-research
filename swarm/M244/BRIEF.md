# Lean proof lane M244 · The physical tilt of the rank one disk

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M244`. Keep the vacuum project intact.

## Assignment

Prove `QS.RankDisk.row_one` for
[12](../../lean-pressure/statements/RankOneDisk.md) in
`QS/Lib/RankDiskPhysical.lean`. Use [M225's report](../M225/result.md)
and [the review of the tilt equation](../M225/REVIEW.md#2-row_one).
See X157/disk and its review, X164/audit, and the definitions and
helpers of `RankDiskTilt`, `RankDiskAxis` and `RankDiskFrenet`.

Keep the assumptions of the given strength disk and the diagonal
gauge. Cover both kernel orientations in one theorem as stated.
Choose the form of the frame lemmas to facilitate the subsequent
higher order reconstruction. Preserve the remaining open lemmas,
their consumers and all frozen files. Limit changes to the target,
its imports and documentation, and new helpers with prefix
`QS/Lib/RankDiskFrame`.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M244 check.sh`, commit named
files and use `swarm/sw sync M244` for the lane files.

## Setup

Opus xhigh, 12-13, 4 GB, worktree `~/Code/mhd_wt/M244`. Time limit
5 hours from 2026-12-14 16:49 EST.
