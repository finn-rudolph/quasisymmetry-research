# Lean proof lane M191 · A smaller certificate for the angular determinant

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and
[the pressure build guide](../../lean-pressure/README.md). Use the independent
project `lean-pressure/`, via `swarm/sw lean-pressure M191`. The existing
vacuum project is read-only.

## Assignment

Benchmark the X155 determinant work underlying companion 34, `ZeroPairingJoin`
[776ed0e6](../../knowledge/graph/776ed0e6.md). Use the [companion register](../../rounds/R24/formalization/companions.md),
[the measurement plan](../../rounds/R24/formalization/implementation.md#early-replay-and-measurement-loop),
X155/determinant, X155/checks and the shorter argument in X155/REVIEW.
Choose a meaningful required identity where representation can affect cost.
Document its actual role. Keep numerical examples or optional stronger results
separate from the proof required for the theorem. M190 handles pressure rows
and eliminations independently.

Aim for a reusable Lean proof and a fair comparison of two ways to certify
the same identity. Seek reductions in the mathematics first. Then compare
factoring, shared intermediates, and smaller independent checks with a
proved recombination. Use exact arithmetic and the ordinary kernel. Include
a negative test. Distinguish data generation, elaboration and kernel checking,
warm imports, clean and incremental module cost, total CPU and wall time,
peak memory and independent replay. Give measured numbers where available.
If replay requires the cluster, prepare reproducible commands, revision and
resource requests for ORCH. Report any dependencies on unproved assumptions.

This is a proof library pilot under `QS/Lib/` and `QS/Tests/`. Use the prefix
`AngularDet` for new modules. Use the data and register conventions for
generated files. No edits to the definitions of other lanes. No new public
statement or change to the target. Mathematical proofs within this assignment
are allowed. Run `swarm/sw lean-pressure M191 check.sh`. Commit named project
paths and `swarm/sw sync M191` for the lane files.

## Optimization

The user authorizes developing a faster or lower-memory proof. If a real
bottleneck appears, implement the best improvement you can in this lane.
Keep the mathematical inputs and conclusion fixed. State an exact follow-up
experiment if a broader redesign would pay off. Keep data representations,
checker calls and computational budgets internal to the proofs.

For large packed integers, inspect the distribution of the low 64 bits.
See [M173's controlled comparison](../M173/REVIEW.md) and item 7 of the
plan's certificate policy. If there are many collisions, compare one
equivalent encoding with the same mathematical target. Record both peak
memory and elapsed time. Skip this test if the representation is unrelated.

The [(N) comparator](../../rounds/R24/N_comparator.md) ended with three
memory kills. Name the exact declarations, imports and suggested budgets
for an isolated replay of the real pilot. Preserve both export inputs
and the procedure for regenerating them.

## Setup

Opus xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/M191`. Time limit
4 hours from 2026-12-14 00:50 EST.
