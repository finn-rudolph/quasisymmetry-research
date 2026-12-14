# Lean proof lane M227 · Algebraic dependence of shear and curvature

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M227`. Keep the vacuum project intact.

## Assignment

Prove `IsMixedArcState.false_of_place_mw` in
[MomentFieldDependence](../../lean-pressure/QS/Proofs/MomentFieldDependence.lean)
as required for [10](../../lean-pressure/statements/PeriodicMomentRigidity.md).
Use [X156 §3](../X156/rigidity.md#L172) and its review §4, M212/result
and [M212's referee](../M212/REVIEW.md), [M219's coefficient proofs
and remaining comparisons](../M219/result.md#how-the-results-apply-to-the-equations-of-x156-3),
the M218 valuation tools and M221's power rule. Check all normalizations
and zero or exceptional cases. The statements of the inputs and consumers
should remain unchanged. M222 has the separate order lemma from §2.

Aim at the complete implication. If the work needs a separate general
library result, isolate its precise hypothesis and prove the remaining
steps from it. Use new files prefixed `MomentFieldDependence` and limit
edits in existing files to the open lemma, comments and imports there.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M227 check.sh`, commit named
files and use `swarm/sw sync M227` for the lane files.

## Setup

Opus xhigh, 12-13, 5 GB, worktree `~/Code/mhd_wt/M227`. Time limit
5 hours from 2026-12-14 12:26 EST.
