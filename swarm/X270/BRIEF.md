# Lean proof lane X270 · The bounded integer comparisons for 25

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X270`.

## Assignment

For [25](../../lean-pressure/statements/ClockCurveExclusion.md)
prove `half_four_raw`, `half_two_raw`, `three_quarters_raw` and
`full_four_raw` in
[ClockEndBalanceBounded](../../lean-pressure/QS/Lib/ClockEndBalanceBounded.lean).
Use [X241’s handoff](../X241/certificates.md), [the shorter shared calculation
in the review](../X241/REVIEW_1.md), [X152](../X152/poles.md) and X266’s
[integer jet helpers and four bounded inputs](../X266/inputs.md). Preserve the free amplitudes,
guard each pivot and check that all higher order terms are harmless
in the genuine series. Reuse the checked input rows from X257.

Limit edits there to the four assigned proofs and imports. New helpers
should start with `QS.Lib.ClockBounded` or `QS.Proofs.ClockBounded`.
Coordinate shared imports and access to the latest X257 and X266
modules through ORCH. Other agents own the divergent and leading tests.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 2-3, 5 GB, worktree `~/Code/mhd_wt/X270`. Time limit
5 hours from 2026-12-16 19:54 EST.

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
Place a reason immediately before each set_option maxHeartbeats.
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
