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

## Setup

Astra xhigh, 2-3, 5 GB, worktree `~/Code/mhd_wt/X249`. Time limit
5 hours from 2026-12-15 12:52 EST.

Prefer lean-pressure/QS/Data/ for any new bulky generated output. Include
register rows for new Data files and coordinate them with ORCH. Keep
the mathematical steps in Proofs. Avoid moving existing files in this lane.
Use incremental checks only on the workstation. Work on the conceptual
proof and certificates that naturally fit. Do no memory engineering for
local limits. For larger builds preserve sources and exact commands,
commit your work, request a cluster run and return PAUSED if blocked.
Use judgment around 64 GB peak memory on the cluster. If a large peak
looks hard to reduce, alert ORCH before investing hours. Keep code simple.
Any extra complexity for speed needs a measured gain that justifies it.
Defer substantial optimization until the complete proof is profiled.
