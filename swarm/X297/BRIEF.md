# Lean proof lane X297 · the two linear examples for 27 and 28

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X297`.

## Assignment

Prove the first existential in each of
[27’s witness](../../lean-pressure/QS/Statements/IndependentClockDimension_witness.lean)
and [28’s witness](../../lean-pressure/QS/Statements/IndependentClockExclusion_witness.lean).
Read [27](../../lean-pressure/statements/IndependentClockDimension.md#witnesses),
[28](../../lean-pressure/statements/IndependentClockExclusion.md#witnesses),
[X165’s family](../X165/examples.md), [its review](../X165/REVIEW_1.md)
and [X180’s checks](../X180/REVIEW.md#witnesses).
Keep common formulas together. Verify the nonzero clauses at the
actual parameters, the pair laws and the algebraicity assertions
over each specified field.

Use new modules beginning `QS.Lib.ClockLinearExample` or
`QS.Proofs.ClockLinearExample`. Give the two existentials as separate
named lemmas. If the second example of 28 from X296 is available,
also assemble `IndependentClockExclusion_witness.proof` in the
corresponding proof stub. Coordinate with ORCH. The independent
exponential example for 27 is outside this assignment.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
