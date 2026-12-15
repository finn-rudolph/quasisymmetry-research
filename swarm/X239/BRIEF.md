# Lean proof lane X239 · The moving projective directions from ten jets

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X239`. Keep the vacuum project intact.

## Assignment

For statement 27, prove `Shell.ten_jets`
in `QS/Lib/IndependentClockDimensionCurves.lean`. See [X213/result](../X213/result.md) and its
[referee report](../X213/REVIEW.md), including the references to the
original proofs and their reviews. Assess the finite approach in X213/result
and X153/directions. Distinguish implications over characteristic
zero from the modular rank calculation. First consider a shortcut
that avoids a large rank test. Prove the geometric passage from the
section to the cone. See also X226/REVIEW section 2 on the open
lemmas at revision 344b293 for its application to 13.

If a bulk calculation remains, state the exact finite lemma as a
named obligation, then prove how it gives the geometric result.
Reserve generation and kernel checking of the large certificate
for X251. Give its inputs, guards, source, consumer and a small
first test. Tell ORCH when the statement is ready. No large rank
computations in X239. Keep small calculations with the argument.

See also [X223's review of the principal faces](../X223/REVIEW.md#eleven-tests-at-a-pole)
for the shared application of the degree calculation. Distinguish
the ten equations from the degree of the cut. Where possible keep
the common calculation usable for 20 as well. Leave the other
companion proof to its own lane.

Use new modules with prefix `QS/Lib/ShellDirection`.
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
`swarm/sw sync X239` for the lane files.
