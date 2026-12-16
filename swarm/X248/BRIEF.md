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

## Setup

Astra xhigh, 0-1, 5 GB, worktree `~/Code/mhd_wt/X248`. Time limit
5 hours from 2026-12-15 13:11 EST.

For a short paper and website, keep the argument easy for a fresh agent
to trace through named lemmas. Keep tactics simple. Any module prefix
restriction above applies to Proofs and Lib. Use lean-pressure/QS/Data/
for bulky generated material where practical, with its generator in gen/
and register rows coordinated with ORCH. Point from the mathematical
lemma to the checked identity and generator. Leave existing files in place.
Use incremental checks only on the workstation. Work on the conceptual
proof and certificates that naturally fit. Do no memory engineering for
local limits. For larger builds preserve sources and exact commands,
commit your work, request a cluster run and return PAUSED if blocked.
The local cap is for scheduling only. A few hundred GB per job on an
academic cluster is acceptable. Alert ORCH before costly memory work.
Any extra complexity for speed needs a measured gain that justifies it.
Defer substantial optimization until the complete proof is profiled.
