# Lean proof lane X247 · Physical vertical control and moving transverse arc

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X247`. Keep the vacuum project intact.

## Assignment

Prove the witness of 13 in
`QS/Proofs/TransverseKernelRigidity_witness.lean`.
Read [X177/result](../X177/result.md), its [review](../X177/REVIEW.md)
and the matching English accounts in `lean-pressure/statements/`.
Use [X231's vertical control](../X231/result.md#reuse) for
the physical seed. Check all six identities and the stated value
of G. Verify the moving arc directly, including its failed row.
Keep the two tests independent of the open main proof of 13.

Keep new modules under `QS/Proofs/` or `QS/Lib/` with prefix
`TransverseKernelRigidityWitness`. Keep all main proofs, other witnesses and
existing generators unchanged. Check the axioms of each finished
witness. If a step remains open, isolate it and record precisely
what the next writer can reuse.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Follow [pressure proof checks](../../lean-pressure/README.md#proof-checks)
in place of the generic end check. Build affected targets with cached
dependencies, check their axioms and report the results. ORCH runs
the combined package audit. Commit named files and use
`swarm/sw sync X247` for the lane files.

## Setup

Astra xhigh, 2-3, 5 GB, worktree `~/Code/mhd_wt/X247`. Time limit
5 hours from 2026-12-15 13:23 EST.

For a short paper and website, keep the argument easy for a fresh agent
to trace through named lemmas. Keep tactics simple. Any module prefix
restriction above applies to Proofs and Lib. Use lean-pressure/QS/Data/
for bulky generated material where practical, with its generator in gen/
and register rows coordinated with ORCH. Point from the mathematical
lemma to the checked identity and generator. Leave existing files in place.
Use the pressure guide's targeted end checks. No lane-wide audit or
comparator. Use cached dependencies. Work on the conceptual
proof and certificates that naturally fit. Do no memory engineering for
local limits. For larger builds preserve sources and exact commands,
commit your work, request a cluster run and return PAUSED if blocked.
The local cap is for scheduling only. A few hundred GB per job on an
academic cluster is acceptable. Alert ORCH before costly memory work.
Any extra complexity for speed needs a measured gain that justifies it.
Defer substantial optimization until the complete proof is profiled.
