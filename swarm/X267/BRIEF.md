# Lean proof lane X267 · The projective curve alternatives for 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X267`.

## Assignment

For [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
prove `Fast.Projective.curves` in
[TransverseAlgFamilies](../../lean-pressure/QS/Proofs/TransverseAlgFamilies.lean).
Use [X226’s route](../X226/ROUTE.md), [its review, item 2](../X226/REVIEW.md),
[X153, directions](../X153/directions.md), [the common classification](../X239/result.md),
[the finite cut](../X251/result.md) and [the use in 20](../X259/result.md).
Reuse the existing classification and its checked finite cut. Check the
motion and specialization hypotheses, including arbitrary residue fields
and the case of zero weight-one coordinates. Report anything usable for
the remaining direction tests in 13.

Limit edits there to the assigned theorem and imports. New helpers should
start with `QS.Proofs.TransverseMotion` or `QS.Lib.TransverseMotion`.
Leave all generated modules to X261. Other lanes own TransverseInvPath.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
