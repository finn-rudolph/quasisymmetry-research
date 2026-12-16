# Lean proof lane X265 · The signed residual on the boundary in 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X265`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `signed_lift` in [Selection](../../lean-pressure/QS/Proofs/AlgFastBranchSelection.lean).
Use [X224’s handoff](../X224/result.md#what-remains-on-20),
[X223’s open lemmas](../X223/result.md#open-lemmas), its [review](../X223/REVIEW.md),
[X218’s residual](../X218/result.md), [X153](../X153/boundary.md)
and [X158](../X158/algebraicity.md). Check the substitution on the actual
germs, both signs, exact normalization and each localization. Look for an
argument about regularity of the residual that avoids a lengthy expansion.
Provide the identities useful for the recurrence at the star if available.

In Selection edit only the assigned proof and its imports. New helpers
should start with `QS.Proofs.AlgSignedLift` or `QS.Lib.AlgSignedLift`.
Coordinate shared identities with ORCH. Other agents own the star tests,
secondary series and principal directions.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
