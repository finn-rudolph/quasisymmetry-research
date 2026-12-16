# Lean proof lane X268 · The two stationary tests for 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X268`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md) prove
`Station.first` and `Station.second` in
[AlgFastBranchPoleTests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean).
See [X223’s review](../X223/REVIEW.md), [X224’s handoff](../X224/result.md#what-remains-on-20),
[X218’s residual](../X218/result.md), [X226’s review](../X226/REVIEW.md),
[X153](../X153/directions.md) and [X259](../X259/result.md).
Use the actual residual and its derivative. Check whether 13 already
supplies the required weight-seven specializations. Share the common
calculation across both points and tell ORCH what is reusable.

Edit only the two assigned proofs and imports in the shared file.
New helpers should start with `QS.Proofs.AlgStation` or `QS.Lib.AlgStation`.
X265 owns the signed lift, other lanes own the remaining pole tests.
Coordinate with ORCH before editing a shared helper.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
