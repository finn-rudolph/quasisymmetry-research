# Lean proof lane X240 · Timing and peak memory of split and unsplit certificate proofs

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X240`. Keep the vacuum project intact.

## Assignment

Run on the cluster after maintenance. Measure the cost of splitting
generated proof work in the pressure build. Start with [X209](../X209/result.md)
and its [manifest](../X209/generated.txt). Include X225's continuation if
available. Inventory other generated modules in Proofs, Data and Lib,
including X190, X201, X204, X226, X227 and the generators under `lean-pressure/gen/`.
Compare each distinct workload that is split with the corresponding
unsplit calculation. Identify any missing or infeasible comparisons
explicitly. See the [earlier trials](../../rounds/R24/formalization/benchmarks.md).

Use the same inputs, targets, Lean toolchain and prebuilt dependencies.
Compare matched runs on the same node. Verify that both versions
actually execute equivalent proof checks. Distinguish putting code in
one file from evaluating a single identity without intermediate
checkpoints. Report elapsed time, CPU time and peak resident memory
for a process and for the whole job. Report thread count and parallel
effects. Separate generation, imports and checking where practical.
Keep timeouts and memory failures separate from completed timings.

Coordinate jobs with ORCH via the round job register. Only small
incremental tests locally. Use private scratch copies. Keep the actual
proofs, generators, checker, register, vacuum project and shared caches
intact. Record reproducible commands, hashes and evidence in `swarm/X240/`.
This is a measurement task. No redesign. Point out simple timing gains
that add no complexity. A few hundred GB on a cluster node is fine.
Leave substantial speed work for the complete proof profile.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Report the matched measurements in place of a generic
package check. No comparator. Commit named files and use
`swarm/sw sync X240` for the lane files.

## Setup

Astra xhigh, 6-7, 4 GB, worktree `~/Code/mhd_wt/X240`. Time limit
5 hours from 2026-12-15 14:37 EST.

Read swarm/X252/result.md for the inventory and regeneration traps.
Use only private copies and request cluster measurements through JOBS.
Do not change any actual sources or regenerate in place. Do not
overwrite X225’s two proof tails. Prioritize 23. Use the pressure
guide for the cost comparison. No package audit or comparator.
