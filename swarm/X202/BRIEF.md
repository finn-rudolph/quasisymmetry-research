# Lean proof lane X202 · The physical rows of the rank one disk

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X202`. Keep the vacuum project intact.

## Assignment

Prove `QS.RankDisk.rows` in `QS/Lib/RankDiskPhysical.lean` for
[12](../../lean-pressure/statements/RankOneDisk.md). Read M225/result
and review §4 of the open lemmas, X157/disk, X177/result and review.
Use the reconstruction from M253 and X195. Check the exact degree
ranges, both gauges and the residuals in the frozen statement.
Check the dependencies of 12 after your work.

Use new modules prefixed `QS/Lib/RankPhysicalRow` and limit the edits
to RankDiskPhysical to this lemma, its documentation and imports.
Leave the gauged disk and witness to separate lanes. If further lanes
are needed, isolate exact smaller statements and prove as much as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X202 check.sh`, commit named
files and use `swarm/sw sync X202` for the lane files.

## Setup

Astra xhigh, 4-5, 4 GB, worktree `~/Code/mhd_wt/X202`. Time limit
5 hours from 2026-12-14 22:05 EST.
