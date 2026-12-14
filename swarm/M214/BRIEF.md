# Lean proof lane M214 · Core action and Hessian examples

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M214`. Keep the vacuum project intact.

## Assignment

Prove the frozen witnesses of
[05](../../lean-pressure/statements/CoreActionExtension.md#witness),
[06](../../lean-pressure/statements/PrimitiveRanks.md#witnesses) and
[07](../../lean-pressure/statements/SingularDefectBounds.md#witnesses)
in their corresponding `QS/Proofs/*_witness.lean` files. Use
[X174's report](../X174/result.md), its review and the exact sources
at the heads of the three English statements. See [5a3f3149](../../knowledge/graph/5a3f3149.md),
[a2d18233](../../knowledge/graph/a2d18233.md), X157/disk and its REVIEW.

Start from [M206](../M206/result.md#noticed), the rotation examples and
`RotationExampleInterfaces`. Build reusable lemmas for the examples
that also feature in the rank-one branch. Keep the witness proofs independent
of unfinished main statements where possible. Prove the stated signed and
relabeled examples including all their domain conditions. Keep the main
proofs unchanged, and prefix new modules with `CoreExample`.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M214 check.sh`, commit named
files and use `swarm/sw sync M214` for the lane files.

## Setup

Opus xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/M214`. Time limit
5 hours from 2026-12-14 10:45 EST.
