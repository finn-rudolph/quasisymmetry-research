# Lean proof lane X301 · the constant transverse component example for 21

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X301`.

## Assignment

Prove the second existential in [21’s witness](../../lean-pressure/QS/Statements/ParticularPlaces_witness.lean).
Read [the English specification](../../lean-pressure/statements/ParticularPlaces.md#witnesses),
[X151 B](../X151/constant_T.md#L166), [the review §8](../X151/REVIEW.md#L84)
and [X178’s checks](../X178/REVIEW.md#witnesses).
Check the analytic interval containing zero, the P4 equations and
algebraicity at the chosen center. Show all the stated pole and
regularity conditions hold at the same place in the specified field.

Use new modules beginning `QS.Lib.ConstantTiltExample` or
`QS.Proofs.ConstantTiltExample`. Coordinate any common valuation
work with [X300](../X300/BRIEF.md) via ORCH. If its first existential
is available, also assemble the proof in `QS.Proofs.ParticularPlaces_witness`.
Otherwise give a named lemma for the second half.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
