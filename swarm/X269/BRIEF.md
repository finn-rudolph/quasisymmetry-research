# Lean proof lane X269 · Extract the first two columns in 28

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X269`.

## Assignment

For [28](../../lean-pressure/statements/IndependentClockExclusion.md)
prove `first_column` and `second_column` in
[Projection](../../lean-pressure/QS/Proofs/IndependentClockExclusionProjection.lean).
Use [X260’s support bounds](../X260/result.md#remaining-comparisons),
[X255’s common expansion](../X255/result.md#consumer),
[X214’s argument](../X214/slow.md), [its review](../X214/REVIEW_1.md)
and [X161](../X161/matrix.md). Work with the actual chart of each
place including the logarithms. Check the contributions of free
terms, the boundary cases and both dimensions. Seek the common
calculation and share it with the later three comparisons.

Edit only these proofs and imports in the shared file. New modules
should begin `QS.Lib.ClockColumn` or `QS.Proofs.ClockColumn`.
Other lanes own the opposite, half and full windows. Tell ORCH
early what those lanes can reuse.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
