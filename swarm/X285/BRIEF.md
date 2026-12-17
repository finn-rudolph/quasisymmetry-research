# Lean proof lane X285 · The pure beta direction for 20 and 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X285`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `Vertical.beta` in
[the pole tests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean).
For [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
prove the pure beta exclusion needed by `Path.no_other` as a
separate lemma. Read [X153 V](../X153/directions.md#pure-vertical-directions-v),
[X223’s review](../X223/REVIEW.md), [X226’s review](../X226/REVIEW.md)
and [X267](../X267/result.md). X278 covers the moving line. Check
the filtration and iterated cyclic leading equations on both actual
pressure systems. Address the order argument without assuming a
discrete value group unless available. Keep clear of hypotheses
that depend on `no_other`.

Use new modules beginning `QS.Lib.AlgVerticalBeta`,
`QS.Proofs.AlgVerticalBeta` or `QS.Proofs.TransverseVerticalBeta`.
Limit edits in the pole tests to the assigned theorem and imports.
Leave the fixed ratio and the `no_other` assembly outside this lane.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 2-3, 5 GB, worktree `~/Code/mhd_wt/X285`. Time limit
5 hours from 2026-12-16 22:32 EST.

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
