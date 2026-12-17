# Lean proof lane X293 · large tilt in 20 and 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X293`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `LargeTilt.exclude` in [the pole tests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean).
For [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
give the pure X exclusion for `Path.no_other` as a separate lemma.
See [the third exceptional alternative](../../lean-pressure/QS/Proofs/TransverseAlgProjective.lean),
[X223’s review](../X223/REVIEW.md), [X226’s review §3](../X226/REVIEW.md),
[X153 H](../X153/horizon.md), [X153 L](../X153/lifts.md),
[X157](../X157/algebraic.md#transcendental-g) and [X158](../X158/algebraicity.md).
Seek a common proof, including both boundary families and all
exceptional profiles. Check carefully which dimension bounds are
available at this stage. Avoid a circular use of `Path.no_other`.

Use new modules beginning `QS.Lib.AlgLargeTilt`,
`QS.Proofs.AlgLargeTilt` or `QS.Proofs.TransverseLargeTilt`.
Limit edits in the pole tests to the assigned theorem and imports.
[Coordinate H1](../X292/BRIEF.md) through ORCH. Check for reuse of X281’s
projection at `1421cfd`. Flag distinct mathematical obligations early
so a separate lane can take a genuinely independent part.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 4-5, 5 GB, worktree `~/Code/mhd_wt/X293`. Time limit
5 hours from 2026-12-17 04:51 EST.

An ORCH audit is causing heavy disk contention at launch. Start with the
mathematical proof and source work. Until ORCH updates you, please request
Lean checks on the cluster with specific pins and commands. Do not start
local Lean builds while the disk is overloaded. Check your INBOX for updates.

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
Local agents and ORCH builds together have a 10 GB ceiling. This scheduling
limit is enforced in one shared systemd slice. No workstation memory tuning. A few hundred GB per job on an
academic cluster is acceptable. Alert ORCH before costly memory work.
Choose the simplest version that passes. Test a large direct identity
on the cluster before splitting a calculation. Optimize only when a
real obstacle to verification appears.
