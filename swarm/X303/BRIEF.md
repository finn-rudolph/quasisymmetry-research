# Lean proof lane X303 · the independent exponential example for 27

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X303`.

## Assignment

Prove the second existential in [27’s witness](../../lean-pressure/QS/Statements/IndependentClockDimension_witness.lean).
Read [the English account](../../lean-pressure/statements/IndependentClockDimension.md#witnesses)
and [X180’s checks](../X180/REVIEW.md#witnesses).
Prove both transcendence assertions for the stated Taylor fields
and check the exact signed clocks and all six pair laws. Look for
an elementary argument using the existing differential field and
clock lemmas. This example only requires Riccati among the row equations.

Use new modules beginning `QS.Lib.IndependentExample` or
`QS.Proofs.IndependentExample`. If [X297’s first existential](../X297/BRIEF.md)
is available, also assemble the proof in
`QS.Proofs.IndependentClockDimension_witness`. Otherwise give a
named lemma for the second half and coordinate with ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
