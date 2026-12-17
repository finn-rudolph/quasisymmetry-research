# Lean proof lane X287 · the positive grading and projection in 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X287`.

## Assignment

For [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
prove `Path.fast_grading` in
[TransverseInvPath](../../lean-pressure/QS/Proofs/TransverseInvPath.lean).
Read [X226’s review §6](../X226/REVIEW.md#6-pathfast_grading),
[X153’s grading](../X153/fast.md#grading-at-the-fast-point)
and [X223](../X223/result.md). Look for direct reuse of the
completed local ring, grading and injection in 20. Check the
embedding on the whole orbit field, the finite support condition
on the functional and the surviving angular coordinate.
Take `Center` as supplied. X272 owns its construction.

Use new modules beginning `QS.Lib.TransverseGrading` or
`QS.Proofs.TransverseGrading`. Limit edits in TransverseInvPath to
this proof and its imports. Keep the existing applications intact.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 4-5, 5 GB, worktree `~/Code/mhd_wt/X287`. Time limit
5 hours from 2026-12-16 22:36 EST.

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
