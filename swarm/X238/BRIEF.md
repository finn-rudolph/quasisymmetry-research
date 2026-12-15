# Lean proof lane X238 · Linear and quadratic ideal membership on the fixed section

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X238`. Keep the vacuum project intact.

## Assignment

For statement 27, prove `Horizon.h1_section`
in `QS/Lib/IndependentClockDimensionLocus.lean`. See [X213/result](../X213/result.md) and its
[referee report](../X213/REVIEW.md), including the references to the
original proofs and their reviews. Use X153/lifts and X165/norm.
Read X213's review of the coordinate change, the pivots and the extra
column before taking the phase limit. Work from the actual rows.
Keep the two ideals distinct and verify the quadratic projection.
Leave the velocity lemma and cone classification to their own lanes.

Compare the related projection in [X223's review](../X223/REVIEW.md#six-tests-on-the-signed-boundary).
Check which parts can be shared before specializing any parameter.
Keep the target for 20 separate.

Use new modules with prefix `QS/Lib/HorizonSection`.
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
`swarm/sw sync X238` for the lane files.
