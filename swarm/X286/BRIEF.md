# Lean proof lane X286 · the secondary equilibria in 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X286`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `Path.middle_series` and `Path.right_coefficients` in
[the secondary comparison](../../lean-pressure/QS/Proofs/AlgFastBranchSecondary.lean).
Read [X158](../X158/algebraicity.md#secondary-equilibria),
[the recurrence](../X158/secondary.txt), [X223’s review](../X223/REVIEW.md)
and [X265’s lift](../X265/result.md). Compare X272’s normalized section
and the middle and right proofs for 13 at revision `9f19ad1` via
`git show`. Check which transfer to the differentiated N equation in
20 and which need new input. Request shared modules from ORCH early,
including any pending check. Reuse an existing identity when possible.

Use new modules beginning `QS.Lib.AlgSecondary` or
`QS.Proofs.AlgSecondary`. Limit edits in the secondary comparison to
your two assigned lemmas and imports. Coordinate any common code
with X272 through ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
