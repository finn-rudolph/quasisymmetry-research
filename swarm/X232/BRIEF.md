# Lean proof lane X232 · The mixed equilibrium at the quartic threshold

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X232`. Keep the vacuum project intact.

## Assignment

Prove the witness of 14 in
`QS/Proofs/BinormalMixedRigidity_witness.lean`.
Read [X177/result](../X177/result.md), its [review](../X177/REVIEW.md)
and the matching English accounts in `lean-pressure/statements/`.
Read X177's witness calculations and the mixed example in the
English statement. Check the filling near the minimizing curve,
the chart and the mixed rows at every pressure offset. Look at
M228 and X231 for reusable geometry. Explain any extra local
construction required for this example.

Keep new modules under `QS/Proofs/` or `QS/Lib/` with prefix
`BinormalMixedRigidityWitness`. Keep all main proofs, other witnesses and
existing generators unchanged. Check the axioms of each finished
witness. If a step remains open, isolate it and record precisely
what the next writer can reuse.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X232 check.sh`, commit named
files and use `swarm/sw sync X232` for the lane files.
