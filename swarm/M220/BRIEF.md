# Lean proof lane M220 · Lowering the cost of the quartic input proof

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M220`. Keep the vacuum project intact.

## Assignment

Optimize the most expensive kernel checks of the
[M213 proof](../M213/result.md) of
`QS.PressureInput.c43_input` for the pilot of
[19](../../lean-pressure/statements/PressureRows.md). Read M205's
report and review, M213's observations on the forced tables and
the [benchmarks](../../rounds/R24/formalization/benchmarks.md).
See also the [certificate policy](../../rounds/R24/formalization/implementation.md#certificate-policy-and-size-reduction).

Work on the quartic degree only. Preserve the statement, guard
conditions, axioms and all existing applications to individual and
combined rows. Keep the existing verified route available while
testing an alternative. Avoid adding a second expensive evaluation to
the ordinary build. Check the algebraic equivalences in Lean, make
any data reproducible and include rejection tests. If you replace a
check, update the relevant module comments and give the exact diff
and dependency audit for integration. You can change quartic helpers,
their data and generators within this assignment. Leave all
degree-three modules to M209.

Measure per-process and whole-job memory separately. Compare elapsed
and CPU time with the M213 version under matched conditions. Use the
cluster for large tests, including the original comparisons. Give
ORCH a pinned revision and explicit job instructions. The local
worktree includes the cached M213 modules. A 4 GiB target for the
final checking cost is optional. Report the best defensible tradeoff
and the scope of the independent checks. Do not use native_decide
or new axioms.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M220 check.sh`, commit named
files and use `swarm/sw sync M220` for the lane files.

## Setup

Opus xhigh, 12-13, 5 GB, worktree `~/Code/mhd_wt/M220`. Time limit
5 hours from 2026-12-14 10:03 EST.
