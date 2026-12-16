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

## Setup

Astra xhigh, 0-1, 5 GB, worktree `~/Code/mhd_wt/X233`. Time limit
5 hours from 2026-12-15 12:42 EST.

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
