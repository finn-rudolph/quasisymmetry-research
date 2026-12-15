# Lean proof lane X237 · Compact velocity identities at the isotropic boundary

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X237`. Keep the vacuum project intact.

## Assignment

For statement 27, prove `Horizon.h1_velocities`
in `QS/Lib/IndependentClockDimensionFiniteRing.lean`. See [X213/result](../X213/result.md) and its
[referee report](../X213/REVIEW.md), including the references to the
original proofs and their reviews. Check the fifteen coordinates,
the second derivative of the section parameter and the seven normal
generators. Respect the normalization of w. See X153/horizon and
X165/norm. Account for the apparent negative powers in the velocity
formulas. Keep the fixed section and the cone classification separate.

Use new modules with prefix `QS/Lib/HorizonVelocity`.
Preserve the existing proofs, the other named targets, the witnesses
and all existing generators. If several lanes are needed, derive the
targets from precise smaller lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X237 check.sh`, commit named
files and use `swarm/sw sync X237` for the lane files.
