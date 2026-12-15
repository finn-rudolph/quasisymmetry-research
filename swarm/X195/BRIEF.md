# Lean proof lane X195 · The velocity jet of the rank one disk

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X195`. Keep the vacuum project intact.

## Assignment

Prove `QS.RankDisk.jet_velocity` in
`QS/Lib/RankDiskReconstructVelocity.lean`. This is the last input to
the reconstruction part of [12](../../lean-pressure/statements/RankOneDisk.md).
Read [M253](../M253/result.md), [the calculation by the referee](../M253/REVIEW.md#new-open-lemma),
M225 and M244 with the cited sources. Correct the factor in the nearby
comment identified in M253's review. Check what coordinates are fixed in
each derivative, for both orientations. Reuse the completed comparisons,
especially those of the actual shape.

Use new modules prefixed `QS/Lib/RankVelocity` as needed. Check the
axioms of `reconstructed` in addition to 12. Leave the construction
of the disk, the rows and the witness to their own lanes.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X195 check.sh`, commit named
files and use `swarm/sw sync X195` for the lane files.

## Setup

Astra xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/X195`. Time limit
5 hours from 2026-12-14 20:47 EST.
