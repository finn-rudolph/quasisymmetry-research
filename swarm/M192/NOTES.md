STATUS 05:05 | now: done, result written | since last: varying chart and witness, public fillings, check PASS at 46a2584 | next: none (both witnesses proved without sorry)
# M192 notes

Both frozen witnesses are proved; `swarm/sw lean-pressure M192 check.sh` passes (log: [check.txt](check.txt)).
Status table: `QS.AngularRigidity_witness_resonant.proof` proved, `QS.AngularRigidity_witness_varying.proof` proved;
axioms `propext, Classical.choice, Quot.sound` only. See [result.md](result.md) for the route and the file map.

For a fresh agent: the shared files are `lean-pressure/QS/Proofs/FillingExample*.lean`; the witness files only
assemble `isAngularFilling_resonant`, `isAngularFilling_varying` and the per-level charts from
`FillingExampleFillings.lean`. Build one file with `swarm/sw lean-pressure M192 lake build QS.Proofs.<File>`.
