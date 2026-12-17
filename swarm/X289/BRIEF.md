# Lean proof lane X289 · ordinary zeros of curvature in 25

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X289`.

## Assignment

For [25](../../lean-pressure/statements/ClockCurveExclusion.md)
prove `finite_zero` and `first_zero` in
[the local comparisons](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean).
Read [X211’s handoff](../X211/result.md), [its review, items 4 and 6](../X211/REVIEW.md),
[X151 D](../X151/zero_places.md), [X152 J §1](../X152/global.md)
and [X152 M part 1](../X152/firstplaces.md).
Read [X283’s handoff](../X283/result.md#reuse-for-x289) for the signed identities and the derivative issue at ramified zeros.
Use X290’s checked ordinary order rule and scaled jets at `81bd74a`.
See its NOTES.md. ORCH supplies both modules and build artifacts.
Retain the disjunction of strong and weak bounds in the first
case and the bound on Kp and profile restrictions in the second.
Check both actual systems, keeping the first oscillator as a
parameter where possible.

Use new modules beginning `QS.Lib.ClockZeroPlace` or
`QS.Proofs.ClockZeroPlace`. Limit edits in the local comparisons to
the assigned lemmas and imports. Coordinate any common input for
ordinary units and poles with ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
