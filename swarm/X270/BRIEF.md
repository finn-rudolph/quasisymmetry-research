# Lean proof lane X270 · The bounded integer comparisons for 25

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X270`.

## Assignment

For [25](../../lean-pressure/statements/ClockCurveExclusion.md)
prove `half_four_raw`, `half_two_raw`, `three_quarters_raw` and
`full_four_raw` in
[ClockEndBalanceBounded](../../lean-pressure/QS/Lib/ClockEndBalanceBounded.lean).
Use [X241’s handoff](../X241/certificates.md), [the shorter shared calculation
in the review](../X241/REVIEW_1.md), [X152](../X152/poles.md) and X266’s
[integer jet helpers and four bounded inputs](../X266/inputs.md). Preserve the free amplitudes,
guard each pivot and check that all higher order terms are harmless
in the genuine series. Reuse the checked input rows from X257.

Limit edits there to the four assigned proofs and imports. New helpers
should start with `QS.Lib.ClockBounded` or `QS.Proofs.ClockBounded`.
Coordinate shared imports and access to the latest X257 and X266
modules through ORCH. Other agents own the divergent and leading tests.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
