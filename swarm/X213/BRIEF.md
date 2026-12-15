# Lean proof lane X213 · Dimension with an independent clock

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X213`. Keep the vacuum project intact.

## Assignment

Prove [27](../../lean-pressure/statements/IndependentClockDimension.md)
in `QS/Proofs/IndependentClockDimension.lean`. Read X180/result
and review, X165/norm and REVIEW_1. Work with the real Taylor germ
of the statement. Check the reviewer's shortcut when the norm
vanishes. Account for the separate claim of independence when the
dimension is three. Keep general field tools reusable.

Use new modules starting with `QS/Proofs/IndependentClockDimension` or
`QS/Lib/IndependentClockDimension`. Keep other companion proofs, existing
generators and witnesses unchanged. Where several lanes are needed,
derive the target from precise smaller lemmas and prove as many as
possible. Identify the sources and dependencies of each open step.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X213 check.sh`, commit named
files and use `swarm/sw sync X213` for the lane files.

## Setup

Astra xhigh, 14-15, 4 GB, worktree `~/Code/mhd_wt/X213`. Time limit
5 hours from 2026-12-15 03:24 EST.
