# Lean proof lane X292 · the finite isotropic directions in 20 and 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X292`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `Isotropic.tilt` in [the pole tests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean).
For [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
prove `Path.iso_limit` in [TransverseInvPath](../../lean-pressure/QS/Proofs/TransverseInvPath.lean).
Read [X223’s review](../X223/REVIEW.md), [X226’s review §4](../X226/REVIEW.md),
[X153 P](../X153/directions.md#isotropic-directions-i-with-xune0),
[X153 L](../X153/lifts.md), [X158](../X158/algebraicity.md),
[X265](../X265/result.md), and X281’s H1 projection at `1421cfd`.
Seek a common argument. Check both signs, the equilibrium and the
exceptional profiles. Account for reaching the section where the
projection applies. Look for an exclusion valid on the image closure
that can serve the fixed vertical test too. Flag any dependence on
`Path.no_other` when communicating reusable statements.

Use new modules beginning `QS.Lib.AlgIsotropic`,
`QS.Proofs.AlgIsotropic` or `QS.Proofs.TransverseIsotropic`.
Limit edits in the two existing modules to these theorems and imports.
Use the named projection through the existing interface. Ask ORCH for
any needed shared files and caches from X281 or X272. Coordinate H1
with the large tilt and fixed vertical work through ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
