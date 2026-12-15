# Lean proof lane X205 · The binormal slice with no mixed cubic

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X205`. Keep the vacuum project intact.

## Assignment

Prove `drift_arc_S_const` in `QS/Proofs/RankSliceForcing.lean`
and `slice_vanishes` in `QS/Proofs/RankSlicePhysical.lean`
for [15](../../lean-pressure/statements/BinormalSliceRigidity.md).
Read [M233](../M233/result.md) and [its review](../M233/REVIEW.md),
X157/disk and X177/result and review. Check the corrected rows, both
branches of the physical conclusion and the uses of the open interval.
Use the row jets connected in X190.

Use new modules prefixed `QS/Proofs/SliceDrift` or
`QS/Lib/SliceDrift`. Preserve all other proofs and the witness.
If further work is needed, prove the implication from precise smaller
lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X205 check.sh`, commit named
files and use `swarm/sw sync X205` for the lane files.

## Setup

Astra xhigh, 2-3, 4 GB, worktree `~/Code/mhd_wt/X205`. Time limit
5 hours from 2026-12-15 03:04 EST.
