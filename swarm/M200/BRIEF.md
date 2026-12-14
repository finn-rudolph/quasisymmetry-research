# Lean proof lane M200 · Use the smaller certificates for C, M and N

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md`. Use `swarm/sw lean-pressure M200` and
`swarm/sw run M200`. Leave `lean/` intact.

## Assignment

Follow up the [M193 benchmark](../M193/result.md), especially its
recommendation, build totals, regressions and sizing of C and M.
Use [M190](../M190/result.md), X151, X162 and
[the measurement plan](../../rounds/R24/formalization/implementation.md#early-replay-and-measurement-loop).
Make the smaller proof usable directly for N, without importing the unused
guard tables or any duplicate multipliers. Test the same idea on C and M.
Prefer the better proof per row after measurements. Reuse one soundness
theorem. Keep all original hypothesis and conclusion types, including
guards, signs, derivation data and the exact row and model versions.
The derivation of the physical input equations remains separate.

## Decisions

The relevant M190 and M193 data files are drafts. You may reorganize
their generators and proof code. Preserve the original benchmark as a
reproducible comparison at its exact git revision. Keep the old runs
and reports intact. If migrating to the faster route, keep the expensive
original checks and superseded data out of the default build, retaining
reproduction instructions. Retain the original theorem names for callers.
Prove equivalence against the original statements and data, including in a
temporary comparison build if necessary. A digest alone is insufficient.
Update the draft generated data entries following the register conventions.
No changes to frozen files, public statements, witnesses, or unrelated work.
All small proofs within scope are allowed.

## Deliverables

Run controls including corrupted input. Verify deterministic regeneration,
the exact statements, package and axiom audit, and
`python3 lean-pressure/interfaces.py --files`. Compare wall time, CPU and
peak memory under identical conditions with the earlier route. Include
new dependencies, generation and the combined three-row build. Separate
the largest kernel check from ordinary compilation. Test the actual exports
with all six checkers, including replay from the public names used by callers.
Distinguish virtual address space from peak resident memory. Report every
failure and retain commands, hashes, revisions and measurements.
Run `swarm/sw lean-pressure M200 check.sh`, commit named project files and
use `swarm/sw sync M200` for lane files.

## Setup

Opus xhigh, 12-15, 4 GB, worktree `~/Code/mhd_wt/M200`. Time limit
5 hours from 2026-12-14 03:52 EST.
