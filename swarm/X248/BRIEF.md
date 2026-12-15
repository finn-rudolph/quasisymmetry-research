# Lean proof lane X248 · The radial example and the local travelling wave

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X248`. Keep the vacuum project intact.

## Assignment

Prove the witness of 15 in
`QS/Proofs/BinormalSliceRigidity_witness.lean`.
Read [X177/result](../X177/result.md), its [review](../X177/REVIEW.md)
and the matching English accounts in `lean-pressure/statements/`.
Use [X231's radial control](../X231/result.md#reuse) and the
moment identities of 15 for the physical part. Give a separate
construction of the local wave on the required interval. Distinguish
the local identity tests from periodicity and physical nesting.

Keep new modules under `QS/Proofs/` or `QS/Lib/` with prefix
`BinormalSliceRigidityWitness`. Keep all main proofs, other witnesses and
existing generators unchanged. Check the axioms of each finished
witness. If a step remains open, isolate it and record precisely
what the next writer can reuse.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X248 check.sh`, commit named
files and use `swarm/sw sync X248` for the lane files.
