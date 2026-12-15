# Lean proof lane X203 · Gauged disk at a rank one core

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X203`. Keep the vacuum project intact.

## Assignment

Prove `QS.RankDisk.exists_gauged_disk` in
`QS/Lib/RankDiskPhysical.lean` for
[12](../../lean-pressure/statements/RankOneDisk.md). Read M225/result
and the referee on this lemma, X157/disk, X177 and the cited reviews.
Preserve the actual small leaves and action, required gauge choices
and normalization, and check both orientations. Use any relevant
general results from M246 and X188 that really apply at rank one.

Use new modules prefixed `QS/Lib/RankGauge`. Edit only this lemma, its
documentation and imports in RankDiskPhysical. The rows are assigned
separately. Leave witnesses alone. If further work is needed, prove
the implication from precise smaller lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X203 check.sh`, commit named
files and use `swarm/sw sync X203` for the lane files.

## Setup

Astra xhigh, 6-7, 4 GB, worktree `~/Code/mhd_wt/X203`. Time limit
5 hours from 2026-12-15 01:47 EST.
