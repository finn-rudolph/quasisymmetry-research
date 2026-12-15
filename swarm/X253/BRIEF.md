# Lean proof lane X253 · A meridian from the joint atlas

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X253`. Keep the vacuum project intact.

## Assignment

Implement the shorter topological proof proposed in X250's review,
section 3, for [42](../../lean-pressure/statements/PreferredHelicity.md).
Read that review and its referee report, the proof of 01 and the existing
`PreferredLeaf_meridian` and `PreferredRep_main` in
`QS/Proofs/PreferredHelicity.lean`. Verify the hypotheses, the signs
of the two windings and the topology of the projected loop.

The objective is the unchanged statement of 42, retaining all the
marking clauses. First check that the chart argument can be made
with precisely the available assumptions and no import cycle. If
successful, prove it in Lean and use it in the proof of 42. Keep the
independent planar result available outside the new proof's imports.
Preserve the old proof until the alternative checks. Keep the simplest
verified route if the alternative does not improve matters.

Work in `QS/Proofs/PreferredHelicity.lean` and modules prefixed
`QS/Proofs/PreferredAtlas`. Leave the general plane results, witnesses,
other companions and generated files alone. Include evidence that
the proof uses the intended dependencies.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Follow [pressure proof checks](../../lean-pressure/README.md#proof-checks)
in place of the generic end check. Build affected targets with cached
dependencies, check their axioms and report the results. ORCH runs
the combined package audit. Commit named files and use
`swarm/sw sync X253` for the lane files.
