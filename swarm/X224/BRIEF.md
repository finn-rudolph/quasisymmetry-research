# Lean proof lane X224 · The two finite comparisons on the fast branch

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X224`. Keep the vacuum project intact.

## Assignment

For statement 20, prove `fast_early` and `fast_pair`
in `QS/Proofs/ParticularAlgSurface.lean`. See [X199/result](../X199/result.md) and its
[referee report](../X199/REVIEW.md), including the references to the
original proofs and their reviews. See X199/fast and X153 F. Work with
the stipulated frame. Verify earlier coefficients before the two
quadratic parts, preserving the constant coefficient of the residual.
Justify any truncations in the degree filtration. Preserve X223's
work on the boundary component.

Use new modules with prefix `QS/Proofs/AlgFastRows`.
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
`swarm/sw sync X224` for the lane files.
