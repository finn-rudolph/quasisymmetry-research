# Lean proof lane X279 · The two second-pair windows in 28

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X279`.

## Assignment

For [28](../../lean-pressure/statements/IndependentClockExclusion.md)
prove `Site.half_window` and `Site.full_window` in
[Projection](../../lean-pressure/QS/Proofs/IndependentClockExclusionProjection.lean).
See [X165](../X165/second.md), [X214’s route](../X214/slow.md#4-and-5--second-pair-square),
[the review](../X214/REVIEW_1.md#five-local-admissions),
[X260’s support bounds](../X260/result.md#entry-point) and
[X269’s column equations](../X269/result.md#for-the-three-window-proofs).
The two first-order columns and 27 are proved in this tree.

First test X277’s proposed full-speed support shortcut in
`git show 183e323:swarm/X277/NOTES.md`. Check the borderline term
before relying on the shortcut. Extract the two square responses
from the actual series. Check the
weights, both source terms, the possible constant part of the logarithm
and the normalization in the log-square coefficient. Reuse common steps
where applicable. Coordinate shared support or log lemmas with the
opposite-polarization work in X277 via ORCH. Use new modules beginning
`QS.Lib.ClockSquare` or `QS.Proofs.ClockSquare`. Only edit the assigned
lemmas and imports in Projection.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
