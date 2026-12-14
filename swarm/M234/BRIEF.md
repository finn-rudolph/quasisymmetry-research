# Lean proof lane M234 · Coefficients at a place over infinity

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M234`. Keep the vacuum project intact.

## Assignment

Complete `QS.MomentField.exists_puiseux_coef` in
`QS/Lib/MomentFieldDependenceSeries.lean` for
[10](../../lean-pressure/statements/PeriodicMomentRigidity.md).
Read [M227's result](../M227/result.md) and [the review](../M227/REVIEW.md),
[X156 §3](../X156/rigidity.md#L172) and its review, M219 on coefficient
comparisons and M218, M221 and M222 on valuations, coordinate
derivations and the differential order estimate. Preserve the
consumer in `MomentFieldDependence` and its exceptional cases.

Use the corrected hypothesis z ≠ 0 and the given place. See
[the initial review](../M227/REVIEW_initial.md) on the value at zero,
and the new review on coefficient fields and normalization.
Aim at the full library statement. Distinguish the leading coefficient
identities from any assertions about arbitrary higher coefficients.
Avoid duplicating the existing derivation and valuation proofs.
Use new modules prefixed `MomentFieldCoef`. Edit existing files
only for the proof of the open lemma, imports and related comments.
Report any simplification of the hypotheses or conclusion that
would suffice for these callers.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M234 check.sh`, commit named
files and use `swarm/sw sync M234` for the lane files.

## Setup

Opus xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/M234`. Time limit
5 hours from 2026-12-14 14:49 EST.
