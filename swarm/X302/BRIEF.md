# Lean proof lane X302 · the quadratic turning example for 24

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X302`.

## Assignment

Prove [24’s witness](../../lean-pressure/QS/Statements/ActiveClockField_witness.lean).
Read [the English statement](../../lean-pressure/statements/ActiveClockField.md#witness),
[X164](../X164/controls.md#the-two-tests-on-one-conic) and
[X179’s exact checks](../X179/REVIEW.md#witnesses).
Check the turn at the specified center, both phases, all P4 rows
and algebraicity over the actual clock. Verify the signed frequency
and the amplitude. Seek reuse of [X264’s conic machinery](../X264/result.md#argument-and-reuse).

Use new modules beginning `QS.Lib.ClockTurnExample` or
`QS.Proofs.ClockTurnExample` and `QS.Proofs.ActiveClockField_witness`.
Coordinate shared analytic and algebraic conic lemmas with
[X296](../X296/BRIEF.md) through ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
