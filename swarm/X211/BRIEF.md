# Lean proof lane X211 · Exclusion of algebraic curvature over the clock

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X211`. Keep the vacuum project intact.

## Assignment

Prove [25](../../lean-pressure/statements/ClockCurveExclusion.md)
in `QS/Proofs/ClockCurveExclusion.lean`. Read X179/result §25
and review, X152 R and the reviewed source map in the companion.
Use 24 through its frozen interface. Work at a single Taylor center
and account for all forced rows. Identify any valuation or series
arguments already available in this package. Avoid adding analytic
arc hypotheses. Report any missing finite identities precisely.

Use new modules starting with `QS/Proofs/ClockCurveExclusion` or
`QS/Lib/ClockCurveExclusion`. Keep other companion proofs, existing
generators and witnesses unchanged. Where several lanes are needed,
derive the target from precise smaller lemmas and prove as many as
possible. Identify the sources and dependencies of each open step.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X211 check.sh`, commit named
files and use `swarm/sw sync X211` for the lane files.

## Setup

Astra xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/X211`. Time limit
5 hours from 2026-12-15 03:42 EST.
