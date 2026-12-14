# Lean proof lane M228 · Geometry of both rank one examples

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M228`. Keep the vacuum project intact.

## Assignment

Complete the [06](../../lean-pressure/statements/PrimitiveRanks.md) and
[07](../../lean-pressure/statements/SingularDefectBounds.md) witnesses.
Prove the four remaining meridian and rotational chart lemmas for both
controls in `QS/Proofs/CoreExampleControlsGeo.lean`. Read
[M214/result](../M214/result.md), its [referee's geometric constructions](../M214/REVIEW.md#four-new-sorry-lemmas),
the frozen definition `QS/Defs/RankExamples.lean` and X174's witness
checks. Use the original examples, with their precise domains and
normalizations. Preserve their application to 12 and 16.

Keep every consumer unchanged. Use new helper modules prefixed
`CoreControl`. Limit changes to existing files to the four open
lemmas, necessary imports and related documentation.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M228 check.sh`, commit named
files and use `swarm/sw sync M228` for the lane files.

## Setup

Opus xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/M228`. Time limit
5 hours from 2026-12-14 12:37 EST.
