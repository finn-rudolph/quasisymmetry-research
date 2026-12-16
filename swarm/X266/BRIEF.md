# Lean proof lane X266 · Divergent integer tests for 25

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X266`.

## Assignment

For [25](../../lean-pressure/statements/ClockCurveExclusion.md)
prove `third_raw`, `second_integer` and `seven_raw` in
[ClockEndBalanceDivergent](../../lean-pressure/QS/Lib/ClockEndBalanceDivergent.lean).
Use the [D1–D3 handoff](../X241/certificates.md),
[referee's derivation](../X241/REVIEW_1.md) and [X152](../X152/poles.md).
Check the lower order hypotheses, the velocity normalization, both clock
signs and any free parameters. Seek a common derivation on the actual
integer jets and record how the bounded tests can reuse it.

Limit edits there to the three assigned proofs and imports. Use helper
modules beginning `QS.Lib.ClockDivergent` or `QS.Proofs.ClockDivergent`.
Keep the existing applications intact. Share any reusable jet lemmas with
ORCH early. Other agents own the bounded and stationary tests.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
