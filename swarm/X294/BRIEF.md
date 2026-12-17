# Lean proof lane X294 · the fixed vertical direction in 20 and 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X294`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `Vertical.axis` in [the pole tests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean)
and check `Vertical.fixed`. For [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
give the fixed vertical exclusion for `Path.no_other` as a separate lemma.
Read [X223’s review](../X223/REVIEW.md), [X226’s review §3](../X226/REVIEW.md),
[X153 P](../X153/directions.md#pure-vertical-directions-v),
[X157](../X157/algebraic.md#transcendental-g), [X158](../X158/algebraicity.md)
and [X278](../X278/result.md). Seek a common argument. Check the
isolation step on the image closure, the ideal containment and
the local derivation. Avoid assuming a bound whose proof uses
`Path.no_other`. Check for a shorter route via the valuation itself.

Use new modules beginning `QS.Lib.AlgFixedVertical`,
`QS.Proofs.AlgFixedVertical` or `QS.Proofs.TransverseFixedVertical`.
Limit edits in the pole tests to the assigned theorem and imports.
[Coordinate the isotropic exclusion](../X292/BRIEF.md) through ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
