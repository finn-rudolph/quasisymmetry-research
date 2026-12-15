# Lean proof lane X228 · Two affine pole tests

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X228`. Keep the vacuum project intact.

## Assignment

For statement 21, prove `double_test` and `linear_test`
in `QS/Proofs/ParticularPlaceTilts.lean`. See [X200/result](../X200/result.md) and its
[referee report](../X200/REVIEW.md), including the references to the
original proofs and their reviews. Use X151 I and L, including the
change to the normalized variables. Check nonvanishing before any
division. Verify all resultant comparisons in Lean under exactly
the available real or complex hypotheses.

Use new modules with prefix `QS/Proofs/PlaceAffine`.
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
`swarm/sw sync X228` for the lane files.
