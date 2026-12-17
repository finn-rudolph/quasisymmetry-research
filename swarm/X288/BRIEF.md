# Lean proof lane X288 · the zero-velocity angular axis in 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X288`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `Angle.axis` in
[the pole tests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean).
Read [X153 A](../X153/directions.md#angular-directions-a),
[X223’s review](../X223/REVIEW.md) and [X259](../X259/result.md).
Check both signs of the velocity parameter, isolation of the
direction and the local rank argument on the actual pressure system.
Use X259’s stronger finite alternative if helpful.

Use new modules beginning `QS.Lib.AlgAngleAxis` or
`QS.Proofs.AlgAngleAxis`. Limit edits in the pole tests to the assigned
theorem and imports. Coordinate shared local ring arguments with ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
