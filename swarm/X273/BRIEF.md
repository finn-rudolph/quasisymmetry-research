# Lean proof lane X273 · Polynomial matrices for the two mixed profiles of 25

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X273`.

## Assignment

For [25](../../lean-pressure/statements/ClockCurveExclusion.md), carry out
item 2 of [X242’s review](../X242/REVIEW.md#recommended-division-of-work).
Use [X258’s handoff](../X258/projection.md), [its review](../X258/REVIEW.md),
[the recurrence](../../lean-pressure/QS/Lib/ClockMixedJetEight.lean)
and [both targets](../../lean-pressure/QS/Lib/ClockMixedPoleProjection.lean).
Check which route is simplest before expanding either calculation.
Start with the exact pivot and degree reductions. Certify the three
polynomial minors, bounds and top factors for both profiles. Account
for both exceptional values and the free amplitude, in both embeddings.
Check the first fast minor early. Communicate a precise interface to ORCH
for X274 as soon as possible. Separate transferable algebra from a large
family of evaluations if needed, recording the exact checks for a follow-up.
No additional assumption on a frozen statement is available.

Use new modules beginning with `QS.Lib.ClockProfile` or
`QS.Proofs.ClockProfile`. You own the application to `Jet.exclude_fast`
and `Jet.exclude_linear` in ClockMixedPoleProjection once the lemmas are
available. X274 owns the Sylvester step. Coordinate a common coefficient
ring, the shared column operation and the precise interface with ORCH.
Leave all unrelated statements alone.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
