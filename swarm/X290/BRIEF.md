# Lean proof lane X290 · ordinary units of curvature in 25

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X290`.

## Assignment

For [25](../../lean-pressure/statements/ClockCurveExclusion.md)
prove `finite_unit` and `first_unit` in
[the local comparisons](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean).
Read [X211’s handoff](../X211/result.md), [its review, items 5 and 7](../X211/REVIEW.md),
[X152 J §1](../X152/global.md#1-transfer-at-ordinary-places)
with its X151 sources and [X152 M part 2](../X152/firstplaces.md#finite-nonzero-curvature).
Check ramified branches allowing the second pair. Keep the
profile restrictions, the regular G conclusion and the bounds
needed at 26/3. Seek one common proof with the first oscillator
as a parameter.

Use new modules beginning `QS.Lib.ClockUnitPlace` or
`QS.Proofs.ClockUnitPlace`. Limit edits in the local comparisons to
the assigned lemmas and imports. Coordinate any common input for
ordinary zeros and poles with ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
