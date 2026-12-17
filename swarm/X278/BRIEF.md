# Lean proof lane X278 · The moving vertical line for 20 and 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X278`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `Vertical.line` in
[the pole tests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean).
See [X153 V](../X153/directions.md#pure-vertical-directions-v),
[the review](../X223/REVIEW.md), [X259’s conic argument](../X259/result.md)
and [the vertical minor](../../lean-pressure/QS/Lib/IndependentClockDimensionVertical.lean).
[The handoff for 13](../X267/result.md#for-the-other-direction-tests)
and [X226’s review](../X226/REVIEW.md) identify a related test in
`Path.no_other`.

Prefer a shared argument which also proves the moving vertical exclusion
needed for [13](../../lean-pressure/statements/TransverseKernelRigidity.md).
Give that specialization as its own lemma if feasible. Check carefully
that any derivation of the residue identities is legitimate. Keep clear
of assumptions available only after `no_other`.

Use new modules beginning `QS.Proofs.AlgVerticalLine`,
`QS.Lib.AlgVerticalLine` or `QS.Proofs.TransverseVerticalLine`.
Only edit the assigned lemma and imports in the pole tests. Leave the
fixed ratio and pure beta direction to separate work. Relay useful
interfaces and needs for shared modules through ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 0-1, 5 GB, worktree `~/Code/mhd_wt/X278`. Time limit
5 hours from 2026-12-16 20:17 EST.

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
