# Lean proof lane X256 · Polar equations for the transverse kernel

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X256`. Preserve the vacuum project.

## Assignment

For [statement 13](../../lean-pressure/statements/TransverseKernelRigidity.md),
prove `Path.polar_rows` in
[TransverseInvPath](../../lean-pressure/QS/Proofs/TransverseInvPath.lean).
Read [X226’s calculation](../X226/ROUTE.md#the-compact-chart-and-the-polar-row-calculation),
the first of [the six reviewed obligations](../X226/REVIEW.md#six-open-lemmas)
and the original argument referenced there. Use the actual path equations.
Check that intermediate derivative estimates do not already assume the
conclusion. Look for an argument common to both estimates before expanding.

Use new modules beginning `QS/Proofs/TransversePolar` or
`QS/Lib/TransversePolar`. Limit edits to TransverseInvPath to imports
and the assigned proof. Preserve the other obligations and consumers,
including the end tests. All small proofs within scope are allowed.
Do not edit frozen files, witnesses or existing generators. Follow the
pressure guide for targeted builds and axiom checks. Record any open
mathematical or finite calculation with its exact inputs and use.
Commit named files and sync the lane.

## Setup

Astra xhigh, 14-15, 5 GB, worktree `~/Code/mhd_wt/X256`. Time limit
5 hours from 2026-12-16 11:39 EST.

For a short paper and website, keep the argument easy for a fresh agent
to trace through named lemmas. Before expanding a family of cases, look
for a mathematical shortcut. For a large new certificate family outside
your assignment, derive your result from the precise named obligation
and hand off its inputs, guards, source, consumer and first test to ORCH.
Keep small checks with their argument. Any module prefix
restriction above applies to Proofs and Lib. Use lean-pressure/QS/Data/
for bulky generated material where practical, with its generator in gen/
and register rows coordinated with ORCH. Point from the mathematical
lemma to the checked identity and generator. Leave existing files in place.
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
