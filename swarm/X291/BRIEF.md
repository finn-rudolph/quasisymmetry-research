# Lean proof lane X291 · ordinary poles of curvature in 25

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X291`.

## Assignment

For [25](../../lean-pressure/statements/ClockCurveExclusion.md)
prove `ordinary_table` and `ordinary_partner` in
[the local comparisons](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean).
Read [X211’s handoff](../X211/result.md), [its review, items 8 and 9](../X211/REVIEW.md),
[X151 J](../X151/spin.md#why-every-infinity-now-has-the-same-type),
[X152 J §1](../X152/global.md#1-transfer-at-ordinary-places),
[X152 L](../X152/mixed.md) and [X152 M part 3](../X152/firstplaces.md#ordinary-curvature-poles-of-slope-at-most-one).
Check the full table and the cancellations in both cases of
`AtPole`, including the normalization of F. Seek common estimates
for the two proofs and look for reuse of the existing pole analysis.

Use new modules beginning `QS.Lib.ClockOrdinaryPole` or
`QS.Proofs.ClockOrdinaryPole`. Limit edits in the local comparisons to
the assigned lemmas and imports. Coordinate any common argument for
ordinary zeros and units with ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 2-3, 5 GB, worktree `~/Code/mhd_wt/X291`. Time limit
5 hours from 2026-12-16 23:30 EST.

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
