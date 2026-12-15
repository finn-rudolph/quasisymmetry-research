# Lean proof lane X233 · Both signs of the definite primitive

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X233`. Keep the vacuum project intact.

## Assignment

Prove the witness of 17 in
`QS/Proofs/DefiniteBoozerDisk_witness.lean`.
Read [X175/result](../X175/result.md), its [review](../X175/REVIEW.md)
and the matching English accounts in `lean-pressure/statements/`.
Use the varying example from 41 and its reflection. Check the
angular filling, core data and signature for both signs and every
pressure offset. Reuse the existing example proofs. See X188
for how these controls enter the disk theorem.

Keep new modules under `QS/Proofs/` or `QS/Lib/` with prefix
`DefiniteBoozerDiskWitness`. Keep all main proofs, other witnesses and
existing generators unchanged. Check the axioms of each finished
witness. If a step remains open, isolate it and record precisely
what the next writer can reuse.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X233 check.sh`, commit named
files and use `swarm/sw sync X233` for the lane files.
