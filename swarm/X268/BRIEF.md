# Lean proof lane X268 · The two stationary tests for 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X268`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md) prove
`Station.first` and `Station.second` in
[AlgFastBranchPoleTests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean).
See [X223’s review](../X223/REVIEW.md), [X224’s handoff](../X224/result.md#what-remains-on-20),
[X218’s residual](../X218/result.md), [X226’s review](../X226/REVIEW.md),
[X153](../X153/directions.md) and [X259](../X259/result.md).
Two reports are on the branches awaiting a joint check. Use
`git show 891554e:swarm/X259/result.md` and
`git show 2ce09a4:swarm/X265/result.md`. Only if a proof directly
requires their helper modules, ask ORCH to bring over those dependencies.
Use the actual residual and its derivative. Check whether 13 already
supplies the required weight-seven specializations. Share the common
calculation across both points and tell ORCH what is reusable.

Edit only the two assigned proofs and imports in the shared file.
New helpers should start with `QS.Proofs.AlgStation` or `QS.Lib.AlgStation`.
X265 owns the signed lift, other lanes own the remaining pole tests.
Coordinate with ORCH before editing a shared helper.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 4-5, 5 GB, worktree `~/Code/mhd_wt/X268`. Time limit
5 hours from 2026-12-16 16:13 EST.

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
