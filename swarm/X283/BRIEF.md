# Lean proof lane X283 · The two exceptional phase obstructions in 25

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X283`.

## Assignment

For [25](../../lean-pressure/statements/ClockCurveExclusion.md)
prove `Common.multiple` and `Common.residue` in
[ClockCurveExclusionBranch](../../lean-pressure/QS/Proofs/ClockCurveExclusionBranch.lean).
Read [X211’s handoff](../X211/result.md), [the review, items 17–18](../X211/REVIEW.md),
[X243’s proof](../X243/result.md) and [X152’s phase argument](../X152/exception.md#use-the-phase-of-the-first-oscillator).
Check the passage to the shifted local equation on the multiple-zero
branch and both one- and two-pair cases on the other branch. Use the
given Laurent and rational hypotheses. Keep the two downstream
conclusions distinct.

Use new modules beginning `QS.Lib.ClockPhase` or
`QS.Proofs.ClockPhase`. Limit edits in the branch module to your
assigned lemmas and imports. Identify any finite step needing a
separate writer early. Prefer a direct common argument.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
