# Lean proof lane X242 · Mixed ordinary pole comparisons

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X242`. Keep the vacuum project intact.

## Assignment

For statement 25, prove `fast_mixed`, `linear_mixed`, `fast_first` and `linear_first`
in `QS/Proofs/ClockCurveExclusionMixed.lean`. See [X211/result](../X211/result.md) and its
[referee report](../X211/REVIEW.md), including the references to the
original proofs and their reviews. Read X152 L and N along with
review items 10–13. Work one chart at a time. Check the extra
rationality and branch conditions explicitly and retain all phases.
Document reusable coefficients and separate the two charts for any
remaining work.

Use new modules with prefix `QS/Lib/ClockMixedPole`.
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
`swarm/sw sync X242` for the lane files.
