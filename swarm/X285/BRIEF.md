# Lean proof lane X285 · The pure beta direction for 20 and 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X285`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `Vertical.beta` in
[the pole tests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean).
For [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
prove the pure beta exclusion needed by `Path.no_other` as a
separate lemma. Read [X153 V](../X153/directions.md#pure-vertical-directions-v),
[X223’s review](../X223/REVIEW.md), [X226’s review](../X226/REVIEW.md)
and [X267](../X267/result.md). X278 covers the moving line. Check
the filtration and iterated cyclic leading equations on both actual
pressure systems. Address the order argument without assuming a
discrete value group unless available. Keep clear of hypotheses
that depend on `no_other`.

Use new modules beginning `QS.Lib.AlgVerticalBeta`,
`QS.Proofs.AlgVerticalBeta` or `QS.Proofs.TransverseVerticalBeta`.
Limit edits in the pole tests to the assigned theorem and imports.
Leave the fixed ratio and the `no_other` assembly outside this lane.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
