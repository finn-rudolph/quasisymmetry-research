# Lean proof lane X245 · The two final harmonic filters

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X245`. Keep the vacuum project intact.

## Assignment

For statement 25, prove `Half.filter` and `Matched.filter`
in `QS/Proofs/ClockCurveExclusionFilters.lean`. See [X211/result](../X211/result.md) and its
[referee report](../X211/REVIEW.md), including the references to the
original proofs and their reviews. Use X152 A and items 21–22
of the review. Check the actual forced rows and preserve both
phases. Justify every cancellation and isolate any remaining finite
comparisons with precise inputs.

Use new modules with prefix `QS/Lib/ClockHarmonic`.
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
`swarm/sw sync X245` for the lane files.
