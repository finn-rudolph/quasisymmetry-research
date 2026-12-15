# Lean proof lane X246 · Two rational-function obstructions on the clock curve

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X246`. Keep the vacuum project intact.

## Assignment

For statement 25, prove `complex_elimination` and `real_elimination`
in `QS/Proofs/ClockCurveExclusionElimination.lean`. See [X211/result](../X211/result.md) and its
[referee report](../X211/REVIEW.md), including the references to the
original proofs and their reviews. Use X152 O and the last
two items of the review. Start from the actual substituted rows.
Verify the nonzero conditions at each cancellation and preserve
all exceptional parameter values. Keep each projection independent.

Use new modules with prefix `QS/Lib/ClockRationalProjection`.
Preserve the existing proofs, the other named targets, the witnesses
and all existing generators. If several lanes are needed, derive the
targets from precise smaller lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Follow [pressure proof checks](../../lean-pressure/README.md#proof-checks)
in place of the generic end check. Build affected targets with cached
dependencies, check their axioms and report the results. ORCH runs
the combined package audit. Commit named files and use
`swarm/sw sync X246` for the lane files.
