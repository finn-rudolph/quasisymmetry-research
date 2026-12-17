# Lean proof lane X291 · ordinary poles of curvature in 25

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X291`.

## Assignment

For [25](../../lean-pressure/statements/ClockCurveExclusion.md)
prove `ordinary_table` and `ordinary_partner` in
[the local comparisons](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean).
Read [X211’s handoff](../X211/result.md), [its review, items 8 and 9](../X211/REVIEW.md),
[X151 J](../X151/spin.md#why-every-infinity-now-has-the-same-type),
[X152 J §1](../X152/global.md#1-transfer-at-ordinary-places),
[X152 L](../X152/mixed.md) and [X152 M part 3](../X152/firstplaces.md#ordinary-curvature-poles-of-slope-at-most-one).
Check the full table and the cancellations in both cases of
`AtPole`, including the normalization of F. Seek common estimates
for the two proofs and look for reuse of the existing pole analysis.

Use new modules beginning `QS.Lib.ClockOrdinaryPole` or
`QS.Proofs.ClockOrdinaryPole`. Limit edits in the local comparisons to
the assigned lemmas and imports. Coordinate any common argument for
ordinary zeros and units with ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
