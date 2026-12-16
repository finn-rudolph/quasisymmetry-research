# Lean proof lane X269 · Extract the first two columns in 28

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X269`.

## Assignment

ORCH will bring X260 at `c111457` and its checked modules into your
worktree during setup. If they have not appeared yet, first read
`git show 5de7d45:swarm/X260/result.md` and check your INBOX.
Do not edit the existing support modules.

For [28](../../lean-pressure/statements/IndependentClockExclusion.md)
prove `first_column` and `second_column` in
[Projection](../../lean-pressure/QS/Proofs/IndependentClockExclusionProjection.lean).
Use [X260’s support bounds](../X260/result.md#remaining-comparisons),
[X255’s common expansion](../X255/result.md#consumer),
[X214’s argument](../X214/slow.md), [its review](../X214/REVIEW_1.md)
and [X161](../X161/matrix.md). Work with the actual chart of each
place including the logarithms. Check the contributions of free
terms, the boundary cases and both dimensions. Seek the common
calculation and share it with the later three comparisons.

Edit only these proofs and imports in the shared file. New modules
should begin `QS.Lib.ClockColumn` or `QS.Proofs.ClockColumn`.
Other lanes own the opposite, half and full windows. Tell ORCH
early what those lanes can reuse.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/X269`. Time limit
5 hours from 2026-12-16 16:23 EST.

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
