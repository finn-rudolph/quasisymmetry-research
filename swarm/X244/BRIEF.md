# Lean proof lane X244 · Order two and slow variations

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X244`. Keep the vacuum project intact.

## Assignment

For statement 25, prove `NoEarly.order_two` and `Slow.estimates`
in `QS/Proofs/ClockCurveExclusionSpin.lean`. See [X211/result](../X211/result.md) and its
[referee report](../X211/REVIEW.md), including the references to the
original proofs and their reviews. Read items 19 and 20 of the
review. Track which local bounds have to be derived from the
original curve and which are supplied. Keep the three mode
absences and both end determinations in scope.

Use new modules with prefix `QS/Lib/ClockSpin`.
Preserve the existing proofs, the other named targets, the witnesses
and all existing generators. If several lanes are needed, derive the
targets from precise smaller lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X244 check.sh`, commit named
files and use `swarm/sw sync X244` for the lane files.
