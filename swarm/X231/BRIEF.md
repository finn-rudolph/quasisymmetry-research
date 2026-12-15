# Lean proof lane X231 · The vertical and radial rank one examples

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X231`. Keep the vacuum project intact.

## Assignment

Prove the witness of 12 in
`QS/Proofs/RankOneDisk_witness.lean`.
Read [X177/result](../X177/result.md), its [review](../X177/REVIEW.md)
and the matching English accounts in `lean-pressure/statements/`.
Use the controls of 06. See [M228, Noticed](../M228/result.md#noticed)
for the filling and signature results and X202, X203 for the disk.
Check the physical claims for every pressure offset and the separate
free row test. Expose the two unit control proofs for use in 13, 15
and 16.

Keep new modules under `QS/Proofs/` or `QS/Lib/` with prefix
`RankOneDiskWitness`. Keep all main proofs, other witnesses and
existing generators unchanged. Check the axioms of each finished
witness. If a step remains open, isolate it and record precisely
what the next writer can reuse.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X231 check.sh`, commit named
files and use `swarm/sw sync X231` for the lane files.

## Setup

Astra xhigh, 4-5, 5 GB, worktree `~/Code/mhd_wt/X231`. Time limit
5 hours from 2026-12-15 08:32 EST.

Use incremental checks. No clean local builds. Use judgment around
64 GB peak memory. If a larger peak looks hard to reduce, alert ORCH
with measurements and options for the user before investing substantial
time. Apply simple time savings immediately if
they add no complexity. Leave major speed changes for final profiling.
Do not split to fit the workstation. For larger builds save the sources
and exact commands, commit your work, request the cluster run and
return PAUSED so the slot is free until that work can resume.
