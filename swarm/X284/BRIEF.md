# Lean proof lane X284 · The isolated spin direction for 20 and 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X284`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `Isolated.exclude` in
[the pole tests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean).
For [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
give the isolated-direction exclusion needed by `Path.no_other`
as a separate lemma. Read [X153’s two comparisons](../X153/directions.md#the-isolated-direction-v1-xuabs0),
[the calculations](../X153/verify_directions.txt),
[X223’s review](../X223/REVIEW.md), [X226’s review](../X226/REVIEW.md)
and [the projective classification](../X267/result.md).
Check both leading systems and their exact guards, including
the second comparison when the tilt is small. Look for a common
lemma. Avoid assuming a bound whose proof uses `no_other`.

Use new modules beginning `QS.Lib.AlgIsolated`,
`QS.Proofs.AlgIsolated` or `QS.Proofs.TransverseIsolated`.
Limit edits in the pole tests to the assigned theorem and imports.
Leave the overall `no_other` assembly to a later step.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 0-1, 5 GB, worktree `~/Code/mhd_wt/X284`. Time limit
5 hours from 2026-12-16 21:16 EST.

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
