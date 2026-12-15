# Lean proof lane X219 · Two signed limits at zero curvature

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X219`. Keep the vacuum project intact.

## Assignment

For statement 21, prove `zero_slow` and `zero_one_sided`
in `QS/Proofs/ParticularPlaceZero.lean`. See [X200/result](../X200/result.md) and its
[referee report](../X200/REVIEW.md), including the references to the
original proofs and their reviews. Use X151 D §§2–3. Treat the
exceptional coefficient and allow one signed variable still to have
a smaller pole. Keep any reusable formal series tools separate.

Use new modules with prefix `QS/Proofs/PlaceZeroSigned`.
Preserve the existing proofs, the other named targets, the witnesses
and all existing generators. If several lanes are needed, derive the
targets from precise smaller lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X219 check.sh`, commit named
files and use `swarm/sw sync X219` for the lane files.
