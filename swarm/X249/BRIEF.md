# Lean proof lane X249 · Reflected rank one examples under scaling

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X249`. Keep the vacuum project intact.

## Assignment

Prove the witness of 16 in
`QS/Proofs/RankOneCircle_witness.lean`.
Read [X177/result](../X177/result.md), its [review](../X177/REVIEW.md)
and the matching English accounts in `lean-pressure/statements/`.
Use [X231's two controls](../X231/result.md#reuse) for the
positive cases. Read [M226's remarks](../M226/result.md#what-i-noticed)
on similarity. Verify the angular filling, core data and signature
for both reflected controls and arbitrary pressure offset. Check the
factors in the label speed and the sign in physical coordinates.

Keep new modules under `QS/Proofs/` or `QS/Lib/` with prefix
`RankOneCircleWitness`. Keep all main proofs, other witnesses and
existing generators unchanged. Check the axioms of each finished
witness. If a step remains open, isolate it and record precisely
what the next writer can reuse.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X249 check.sh`, commit named
files and use `swarm/sw sync X249` for the lane files.
