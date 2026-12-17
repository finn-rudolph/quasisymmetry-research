# Lean proof lane X265 · The signed residual on the boundary in 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X265`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `signed_lift` in [Selection](../../lean-pressure/QS/Proofs/AlgFastBranchSelection.lean).
Use [X224’s handoff](../X224/result.md#what-remains-on-20),
[X223’s open lemmas](../X223/result.md#open-lemmas), its [review](../X223/REVIEW.md),
[X218’s residual](../X218/result.md), [X153](../X153/boundary.md)
and [X158](../X158/algebraicity.md). Check the substitution on the actual
germs, both signs, exact normalization and each localization. Look for an
argument about regularity of the residual that avoids a lengthy expansion.
Provide the identities useful for the recurrence at the star if available.

In Selection edit only the assigned proof and its imports. New helpers
should start with `QS.Proofs.AlgSignedLift` or `QS.Lib.AlgSignedLift`.
Coordinate shared identities with ORCH. Other agents own the star tests,
secondary series and principal directions.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 6-7, 5 GB, worktree `~/Code/mhd_wt/X265`. Time limit
5 hours from 2026-12-16 15:27 EST.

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
