# Lean proof lane X293 · large tilt in 20 and 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X293`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `LargeTilt.exclude` in [the pole tests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean).
For [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
give the pure X exclusion for `Path.no_other` as a separate lemma.
See [the third exceptional alternative](../../lean-pressure/QS/Proofs/TransverseAlgProjective.lean),
[X223’s review](../X223/REVIEW.md), [X226’s review §3](../X226/REVIEW.md),
[X153 H](../X153/horizon.md), [X153 L](../X153/lifts.md),
[X157](../X157/algebraic.md#transcendental-g) and [X158](../X158/algebraicity.md).
Seek a common proof, including both boundary families and all
exceptional profiles. Check carefully which dimension bounds are
available at this stage. Avoid a circular use of `Path.no_other`.

Use new modules beginning `QS.Lib.AlgLargeTilt`,
`QS.Proofs.AlgLargeTilt` or `QS.Proofs.TransverseLargeTilt`.
Limit edits in the pole tests to the assigned theorem and imports.
[Coordinate H1](../X292/BRIEF.md) through ORCH. Check for reuse of X281’s
projection at `1421cfd`. Flag distinct mathematical obligations early
so a separate lane can take a genuinely independent part.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
