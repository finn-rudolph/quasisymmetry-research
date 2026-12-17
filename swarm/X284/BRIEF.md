# Lean proof lane X284 · The isolated spin direction for 20 and 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X284`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `Isolated.exclude` in
[the pole tests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean).
For [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
give the isolated-direction exclusion needed by `Path.no_other`
as a separate lemma. Read [X153’s two comparisons](../X153/directions.md#the-isolated-direction-v1-xuabs0),
[the calculations](../X153/verify_directions.txt),
[X223’s review](../X223/REVIEW.md), [X226’s review](../X226/REVIEW.md)
and [the projective classification](../X267/result.md).
Check both leading systems and their exact guards, including
the second comparison when the tilt is small. Look for a common
lemma. Avoid assuming a bound whose proof uses `no_other`.

Use new modules beginning `QS.Lib.AlgIsolated`,
`QS.Proofs.AlgIsolated` or `QS.Proofs.TransverseIsolated`.
Limit edits in the pole tests to the assigned theorem and imports.
Leave the overall `no_other` assembly to a later step.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
