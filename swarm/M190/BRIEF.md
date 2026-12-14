# Lean proof lane M190 · Cost and verification of finite pressure identities

Read `rules/lean/PROOF_LANE.md`, the conventions in `lean/README.md` and
[the pressure build guide](../../lean-pressure/README.md). Substitute
`lean-pressure/` and `swarm/sw lean-pressure M190` for the project and runner.
Leave `lean/` untouched. Your work belongs in your worktree only.

## Assignment

Implement pilot G of [the plan](../../rounds/R24/formalization/implementation.md).
The source of the finite identities is companion 19, `PressureRows`, in
[the register](../../rounds/R24/formalization/companions.md), graph
[b29712d1](../../knowledge/graph/b29712d1.md). Read X162/disk §3,
X162/cartesian.py, X162/terminal.py and the checks in X152/REVIEW.
For a representative guarded elimination use the source and review for X151
or X153 cited by the companion register. Use the corrected conventions.

This is an independent proof library and measurement pilot, before 19 is
frozen. Work in `QS/Lib/` and `QS/Tests/` with the necessary generators in
`gen/`. Prove actual reusable identities under the relevant hypotheses and
test actual data. Leave the careful statement of 19 and its proof assembly
to later lanes. No public statement, no edits to frozen files or other lanes.
If essential data files are needed, follow the generator, testing, register
and provenance rules. Write no toy premise that assumes a target equality.

## What to measure

The user cares about both elapsed compilation time and peak memory. Prioritize
a real small proof, then a representative demanding case. Compare certificate
sizes, proof checking costs and the effect of sharing and splitting. Give
commands, inputs, scope, observed timings, resource caps, largest unsplit
check and practical advice for scaling. Distinguish standalone Lean checking
from independent replay. If a representative replay needs a cluster job,
give the exact checked revision and requested command and resources to ORCH.
Preserve the trusted base and report unfinished proofs or conditional checks
as such. See X134/measurements.tsv for prior measurements only.

Small proofs are unrestricted within the assignment. Check your work with
`swarm/sw lean-pressure M190 check.sh`. Commit named project files and
use `swarm/sw sync M190` for lane files.

For the comparison use the same identity in each implementation. Time total
CPU, elapsed time, incremental rebuild and memory, keeping separate caches
or controlling import warmup. Compare the cost of producing an intermediate
with the cost of reusing it. Include independent replay where feasible and
one deliberately wrong certificate that must fail. Follow the
[measurement plan](../../rounds/R24/formalization/implementation.md#early-replay-and-measurement-loop).
M191 studies the X155 angular determinant separately.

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

## Setup

Opus xhigh, 12-15, 4 GB, worktree `~/Code/mhd_wt/M190`. Time limit
4 hours from 2026-12-14 00:20 EST.
