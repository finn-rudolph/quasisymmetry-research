# Lean proof lane X286 · the secondary equilibria in 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X286`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `Path.middle_series` and `Path.right_coefficients` in
[the secondary comparison](../../lean-pressure/QS/Proofs/AlgFastBranchSecondary.lean).
Read [X158](../X158/algebraicity.md#secondary-equilibria),
[the recurrence](../X158/secondary.txt), [X223’s review](../X223/REVIEW.md)
and [X265’s lift](../X265/result.md). Compare X272’s normalized section
and the middle and right proofs for 13 at revision `9f19ad1` via
`git show`. Check which transfer to the differentiated N equation in
20 and which need new input. Request shared modules from ORCH early,
including any pending check. Reuse an existing identity when possible.

Use new modules beginning `QS.Lib.AlgSecondary` or
`QS.Proofs.AlgSecondary`. Limit edits in the secondary comparison to
your two assigned lemmas and imports. Coordinate any common code
with X272 through ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 0-1, 5 GB, worktree `~/Code/mhd_wt/X286`. Time limit
5 hours from 2026-12-16 22:34 EST.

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
