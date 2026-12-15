# Lean proof lane X229 · Pole classes and mixtures in the pressure equations

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X229`. Keep the vacuum project intact.

## Assignment

For statement 21, prove `spin_lift`, `spin_test`, `half_residual` and `finite_mixture`
in `QS/Proofs/ParticularPlacePole.lean`. See [X200/result](../X200/result.md) and its
[referee report](../X200/REVIEW.md), including the references to the
original proofs and their reviews. Use X151 J, K and P and preserve the
independence of the limits where needed. If the four steps require
separate lanes, move the remaining targets into independent modules
for those lanes and document the interfaces.

Use new modules with prefix `QS/Proofs/PlaceMixture`.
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
`swarm/sw sync X229` for the lane files.
