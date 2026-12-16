# Lean proof lane X234 · Pressure disks before and after centering

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X234`. Keep the vacuum project intact.

## Assignment

Prove the witnesses of 18–19 in
`QS/Proofs/RadialTransport_witness.lean` and
`QS/Proofs/PressureRows_witness.lean`.
Read [X175/result](../X175/result.md), its [review](../X175/REVIEW.md)
and the matching English accounts in `lean-pressure/statements/`.
Read X233 for the varying example, X188 for the local disk,
and the proofs of 18 and 19 for the gauge and row conventions.
Share the gauged disk between both witnesses. Check the signs
and the nonzero slope on the physical disk. Distinguish the
separate harmonic and algebraic examples from physical claims.

Keep new modules under `QS/Proofs/` or `QS/Lib/` with prefix
`RadialTransportWitness`. Keep all main proofs, other witnesses and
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
`swarm/sw sync X234` for the lane files.

## Setup

Astra xhigh, 12-13, 5 GB, worktree `~/Code/mhd_wt/X234`. Time limit
5 hours from 2026-12-15 14:51 EST.

For a short paper and website, keep the argument easy for a fresh agent
to trace through named lemmas. Before expanding a family of cases, look
for a mathematical shortcut. For a large new certificate family outside
your assignment, derive your result from the precise named obligation
and hand off its inputs, guards, source, consumer and first test to ORCH.
Keep small checks with their argument. Any module prefix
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
Choose the simplest version that passes. Test a large direct identity
on the cluster before splitting a calculation. Optimize only when a
real obstacle to verification appears.
