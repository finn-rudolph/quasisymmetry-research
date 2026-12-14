# Lean proof lane M222 · The differential order at infinity in three parameters

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M222`. Keep the vacuum project intact.

## Assignment

Prove `QS.MomentField.exists_puiseux_order` in
[MomentFieldPuiseux](../../lean-pressure/QS/Lib/MomentFieldPuiseux.lean)
as needed for [10](../../lean-pressure/statements/PeriodicMomentRigidity.md).
Read [X156 §2](../X156/rigidity.md), [M212's review](../M212/REVIEW.md#L90),
the caller in MomentFieldDegree, and [M218](../M218/result.md) on
extension of orders. Preserve the scope of the coordinate derivations,
the order bounds and the chain rule with arbitrary velocities.

Use new modules under `QS/Lib/MomentFieldPuiseux*` and limit edits
of existing modules to the theorem, comments on its status and imports
in MomentFieldPuiseux. Keep the interface and consumers intact. M221 has
the separate one-variable power rule. Coordinate via ORCH if useful.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M222 check.sh`, commit named
files and use `swarm/sw sync M222` for the lane files.

## Setup

Opus xhigh, 4-7, 4 GB, worktree `~/Code/mhd_wt/M222`. Time limit
5 hours from 2026-12-14 12:03 EST.
