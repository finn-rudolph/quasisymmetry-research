# Lean proof lane M201 · From smooth pressure data to the algebraic model

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M201`. Keep the vacuum project intact.

## Assignment

Prove the first of the two remaining obligations in
[M190 §2](../M190/result.md#2-remaining-derivation-from-physical-inputs)
using the now frozen [pressure equations](../../lean-pressure/statements/PressureRows.md).
Read [X175's account of the certificate obligations](../X175/result.md#proof-and-certificate-obligations)
and its [review](../X175/REVIEW.md), [b29712d1](../../knowledge/graph/b29712d1.md),
X162/disk §3, X162/cartesian.py, X151 and X152/REVIEW. See also the
[implementation plan](../../rounds/R24/formalization/implementation.md).

Produce a genuine instance of `QS.RowLift.Model` from the smooth data and
relations of 19 for the regime in the M190 pilot. Work on the correct domain
and justify the derivative operations and every required side condition.
Check this by applying the row theorems as downstream callers would. Define
the resulting evaluation of the input polynomials in a form that the later
proof relating the four input rows to the mathematical recursion can reuse.
Report the exact remaining obligations and scope. Do not use the desired
reduced identities as hypotheses.

Use new proof library modules prefixed `PressureRowModel`. All small proofs
in scope are allowed. Keep the frozen statements and their imports, the row
generators, the original tests and the main proof file of 19 unchanged.
Identify any missing hypothesis by its mathematical meaning at once.
Run `swarm/sw lean-pressure M201 check.sh`, commit named files and use
`swarm/sw sync M201` for the lane files.

## Setup

Opus xhigh, 12-15, 4 GB, worktree `~/Code/mhd_wt/M201`. Time limit
5 hours from 2026-12-14 05:15 EST.
