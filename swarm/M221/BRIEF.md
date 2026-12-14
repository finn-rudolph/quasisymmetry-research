# Lean proof lane M221 · The local power rule for a finite function field

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M221`. Keep the vacuum project intact.

## Assignment

Prove `QS.MomentField.exists_power_rule` in
[MomentFieldLocal](../../lean-pressure/QS/Lib/MomentFieldLocal.lean)
as needed for [10](../../lean-pressure/statements/PeriodicMomentRigidity.md).
Use [M212's review](../M212/REVIEW.md#L111), including the finite generation
correction, its application in MomentFieldPoles, [X156 §4](../X156/rigidity.md)
and [M218's order library](../M218/result.md). Check the necessary assumptions
on the constants, discreteness, the uniform gain and zero remainders.

Use new helper modules under `QS/Lib/MomentFieldPower*`. Keep the existing
interface and consumers. Limit edits to existing files to the power rule,
comments on its status and imports. Coordinate via ORCH if a library lemma
would help M222 on the independent derivations.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M221 check.sh`, commit named
files and use `swarm/sw sync M221` for the lane files.

## Setup

Opus xhigh, 14-15, 4 GB, worktree `~/Code/mhd_wt/M221`. Time limit
5 hours from 2026-12-14 11:37 EST.
