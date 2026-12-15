# Lean proof lane X210 · The clock and curvature field

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X210`. Keep the vacuum project intact.

## Assignment

Prove [24](../../lean-pressure/statements/ActiveClockField.md)
in `QS/Proofs/ActiveClockField.lean`. Read X179/result and review, X152 D,
the rates argument and X162/fields §1. The hypotheses concern
formal Taylor identities at one center. Prove every conclusion of
the frozen statement. See the reviewer’s organization of the seven
claims. Keep any general differential field results reusable.

Use new modules starting with `QS/Proofs/ActiveClockField` or
`QS/Lib/ActiveClockField`. Keep other companion proofs, existing
generators and witnesses unchanged. Where several lanes are needed,
derive the target from precise smaller lemmas and prove as many as
possible. Identify the sources and dependencies of each open step.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X210 check.sh`, commit named
files and use `swarm/sw sync X210` for the lane files.

## Setup

Astra xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/X210`. Time limit
5 hours from 2026-12-14 22:39 EST.
