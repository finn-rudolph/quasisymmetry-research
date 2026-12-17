# Lean proof lane X277 · The opposite polarization at order two in 28

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X277`.

## Assignment

For [28](../../lean-pressure/statements/IndependentClockExclusion.md)
prove `QS.ClockExclusion.Site.opposite_window` in
[Projection](../../lean-pressure/QS/Proofs/IndependentClockExclusionProjection.lean).
Use [X214’s order-two argument](../X214/slow.md#3--opposite-polarization),
[the review](../X214/REVIEW_1.md#five-local-admissions),
[X260’s support bounds](../X260/result.md#entry-point) and
[X269’s column equations](../X269/result.md#for-the-three-window-proofs).
The two first-order columns and 27 are proved in this tree.

Supply the response from the actual series at both specified places,
with the required log terms and the opposite amplitude. Check how the
first vanishing comparison enters the second. Look for an argument
shared with the two second-pair windows and relay it early, but leave
their proofs to X279. Use new modules beginning `QS.Lib.ClockOpposite`
or `QS.Proofs.ClockOpposite`. Only edit the assigned lemma and imports
in Projection. Coordinate changes to other common modules via ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
