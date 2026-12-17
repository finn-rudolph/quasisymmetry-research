# Lean proof lane X296 · the quadratic example for 25, 28 and 29

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X296`.

## Assignment

Prove [25’s witness](../../lean-pressure/QS/Statements/ClockCurveExclusion_witness.lean),
[29’s witness](../../lean-pressure/QS/Statements/PressureP6Rigidity_witness.lean)
and the second existential of [28’s witness](../../lean-pressure/QS/Statements/IndependentClockExclusion_witness.lean)
as a reusable lemma. Read the English companions, [X164’s conic](../X164/controls.md),
[its review](../X164/REVIEW.md), the witness sections in the
[X179](../X179/REVIEW.md#witnesses), [X180](../X180/REVIEW.md#witnesses)
and [X181](../X181/REVIEW.md#witnesses) reviews, and
[X264](../X264/result.md#argument-and-reuse). Use X264’s helix for 29(a).
Use one moving example where possible. Keep the two clock fields
distinct. Check the turn, compatibility, the positive amplitude
and all-center clauses. Use existence of a suitable root if sufficient.

Use new modules beginning `QS.Lib.ClockQuadraticExample` or
`QS.Proofs.ClockQuadraticExample`. Edit the assigned proof stubs for
25 and 29 only. Hand off the lemma for 28 to ORCH. Check for reuse of
the existing conic definitions and pressure checks, noting X254’s
updated pre-P5 application. Coordinate any general conic work with ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
