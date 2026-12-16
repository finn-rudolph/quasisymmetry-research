# Lean proof lane X266 · Divergent integer tests for 25

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X266`.

## Assignment

For [25](../../lean-pressure/statements/ClockCurveExclusion.md)
prove `third_raw`, `second_integer` and `seven_raw` in
[ClockEndBalanceDivergent](../../lean-pressure/QS/Lib/ClockEndBalanceDivergent.lean).
Use the [D1–D3 handoff](../X241/certificates.md),
[referee's derivation](../X241/REVIEW_1.md) and [X152](../X152/poles.md).
Check the lower order hypotheses, the velocity normalization, both clock
signs and any free parameters. Seek a common derivation on the actual
integer jets and record how the bounded tests can reuse it.

Limit edits there to the three assigned proofs and imports. Use helper
modules beginning `QS.Lib.ClockDivergent` or `QS.Proofs.ClockDivergent`.
Keep the existing applications intact. Share any reusable jet lemmas with
ORCH early. Other agents own the bounded and stationary tests.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 4-5, 5 GB, worktree `~/Code/mhd_wt/X266`. Time limit
5 hours from 2026-12-16 15:34 EST.

For a short paper and website, keep the argument easy for a fresh agent
to trace through named lemmas. Before expanding a family of cases, look
for a mathematical shortcut. For a large new certificate family outside
your assignment, derive your result from the precise named obligation
and hand off its inputs, guards, source, consumer and first test to ORCH.
Apply this to inherited algebra too. First decide whether any large
generated files are actually needed. Prefer direct checks from the inputs.
Remove intermediates and splits kept only for old workstation memory
limits. Explain why any large family still needs to be generated.
There is no file size limit. Do not split files for size.
Keep small checks with their argument. Any module prefix
restriction above applies to Proofs and Lib. Use lean-pressure/QS/Data/
for all bulky generated tables and checks, with generators in gen/
and register rows coordinated with ORCH. Point from the mathematical
lemma to the checked identity and generator. Preserve verified inputs until the replacement passes.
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
