# Lean proof lane M206 · Rotation witnesses for the action, defect and axial strength

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M206`. Keep the vacuum project intact.

## Assignment

Prove the three frozen witnesses of
[02](../../lean-pressure/statements/RegularAngularAction.md#witness),
[03](../../lean-pressure/statements/AngularDefect.md#witnesses)
and [04](../../lean-pressure/statements/AxialStrength.md#witnesses)
in their corresponding `QS/Proofs/*_witness.lean` files. See
[5a3f3149](../../knowledge/graph/5a3f3149.md), X172 and X174's results
and reviews, M192, M194 and M196. Reuse the verified filling library.
The hypotheses and domain of the purely poloidal example differ from
the filling examples. Check each action on exactly the prescribed domain.

Prioritize the extended actions for 03, then their application in 04 and
the separate regular example for 02. Make the reusable lemmas on actual
rotations available for later witnesses. Avoid using the main existence
theorem to supply properties of specified maps. Keep helper modules under
the prefix `RotationExample`. Leave the three main proof files untouched.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M206 check.sh`, commit named
files and use `swarm/sw sync M206` for the lane files.

## Setup

Opus xhigh, 4-7, 4 GB, worktree `~/Code/mhd_wt/M206`. Time limit
5 hours from 2026-12-14 07:03 EST.
