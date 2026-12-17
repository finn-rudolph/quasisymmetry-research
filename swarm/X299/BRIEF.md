# Lean proof lane X299 · the particular and cubic examples for 20 and 26

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X299`.

## Assignment

Prove [20’s witness](../../lean-pressure/QS/Statements/ParticularAlgebraicity_witness.lean)
and [26’s witness](../../lean-pressure/QS/Statements/CubicFirstExclusion_witness.lean).
Read both English accounts, [X158 S](../X158/sharpness.md),
[its review](../X158/REVIEW.md), the witness checks of
[X178](../X178/REVIEW.md#witnesses) and [X179](../X179/REVIEW.md#witnesses)
and [X264’s handoff](../X264/result.md#argument-and-reuse).
Use X264’s helix for 26(a). Look for reuse of its full-speed conic for
20(a), or use the simpler data in X178. Seek a single example for
20(b) and 26(b), including the exact sign and variation of the
particular residual. For 26(c) check the effect of changing the higher
pairs on P4. Root existence suffices where uniqueness is unnecessary.

Use new modules beginning `QS.Lib.CubicExample` or
`QS.Proofs.CubicExample` and the two assigned witness proof stubs.
Coordinate any large finite calculation and common conic work with ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
