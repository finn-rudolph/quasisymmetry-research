# Lean proof lane X300 · the half-speed example for 21 and 22

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X300`.

## Assignment

Prove [22’s witness](../../lean-pressure/QS/Statements/ParticularConics_witness.lean)
and the first existential in [21’s witness](../../lean-pressure/QS/Statements/ParticularPlaces_witness.lean)
using a single half-speed example. Read both English companions,
[X178’s checks](../X178/REVIEW.md#witnesses), [X31](../X31/fourth_complete_theorem.md),
[X151 §5](../X151/REVIEW.md#L47) and [X87’s places](../X87/exporter.md#algebraic-controls-at-individual-places).
Use [X264’s handoff](../X264/result.md#argument-and-reuse) for 22(a)
and the conic machinery at both speeds. Check the actual P5 hypotheses
without assuming them in deriving the rows. For 21(a) check all four
places in the same germ field, including the two different limits.
If the construction and the places need separate work, prioritize
the common analytic example with all premises through lower algebraicity
and flag the exact interface to ORCH.

Use new modules beginning `QS.Lib.HalfSpeedExample` or
`QS.Proofs.HalfSpeedExample` and the witness proof stub for 22.
Give the first half of 21 as a named lemma. Coordinate assembly with
the second half through ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
