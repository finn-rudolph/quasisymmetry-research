# Lean proof lane X256 · Polar equations for the transverse kernel

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X256`. Preserve the vacuum project.

## Assignment

For [statement 13](../../lean-pressure/statements/TransverseKernelRigidity.md),
prove `Path.polar_rows` in
[TransverseInvPath](../../lean-pressure/QS/Proofs/TransverseInvPath.lean).
Read [X226’s calculation](../X226/ROUTE.md#the-compact-chart-and-the-polar-row-calculation),
the first of [the six reviewed obligations](../X226/REVIEW.md#six-open-lemmas)
and the original argument referenced there. Use the actual path equations.
Check that intermediate derivative estimates do not already assume the
conclusion. Look for an argument common to both estimates before expanding.

Use new modules beginning `QS/Proofs/TransversePolar` or
`QS/Lib/TransversePolar`. Limit edits to TransverseInvPath to imports
and the assigned proof. Preserve the other obligations and consumers,
including the end tests. All small proofs within scope are allowed.
Do not edit frozen files, witnesses or existing generators. Follow the
pressure guide for targeted builds and axiom checks. Record any open
mathematical or finite calculation with its exact inputs and use.
Commit named files and sync the lane.
