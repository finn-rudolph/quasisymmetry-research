# Lean proof lane X273 · Polynomial matrices for the two mixed profiles of 25

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X273`.

## Assignment

For [25](../../lean-pressure/statements/ClockCurveExclusion.md), carry out
item 2 of [X242’s review](../X242/REVIEW.md#recommended-division-of-work).
Use [X258’s handoff](../X258/projection.md), [its review](../X258/REVIEW.md),
[the recurrence](../../lean-pressure/QS/Lib/ClockMixedJetEight.lean)
and [both targets](../../lean-pressure/QS/Lib/ClockMixedPoleProjection.lean).
Check which route is simplest before expanding either calculation.
Start with the exact pivot and degree reductions. Certify the three
polynomial minors, bounds and top factors for both profiles. Account
for both exceptional values and the free amplitude, in both embeddings.
Check the first fast minor early. Communicate a precise interface to ORCH
for X274 as soon as possible. Separate transferable algebra from a large
family of evaluations if needed, recording the exact checks for a follow-up.
No additional assumption on a frozen statement is available.

Use new modules beginning with `QS.Lib.ClockProfile` or
`QS.Proofs.ClockProfile`. You own the application to `Jet.exclude_fast`
and `Jet.exclude_linear` in ClockMixedPoleProjection once the lemmas are
available. X274 owns the Sylvester step. Coordinate a common coefficient
ring, the shared column operation and the precise interface with ORCH.
Leave all unrelated statements alone.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 0-1, 5 GB, worktree `~/Code/mhd_wt/X273`. Time limit
5 hours from 2026-12-16 17:09 EST.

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
