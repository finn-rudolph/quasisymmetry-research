# Lean proof lane X281 · The common H1 projection for 13 and 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X281`.

## Assignment

For [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
prove `Signed.projection` in `TransverseCenterProjection.lean`
at `9242679`. For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `Signed.TiltCurve.quadratic` in
[the star tests](../../lean-pressure/QS/Proofs/AlgFastBranchStarTests.lean).
Use the H1 handoff in `git show 9242679:swarm/X272/NOTES.md` at 19:27,
[X153’s lifts](../X153/lifts.md), [its check](../X153/verify_lifts.py),
[X157’s transfer](../X157/algebraic.md), [X223’s review](../X223/REVIEW.md)
and [X224’s remaining tests](../X224/result.md#what-remains-on-20).
ORCH supplies X272’s interface.

Seek a common calculation with both specializations. Check which
terms of the actual pressure equations each ideal comparison requires.
In particular, verify the linear projection at all values of the
parameter where needed. Retain the guards used in both applications.
Use new modules beginning `QS.Proofs.AngularHOne` or
`QS.Lib.AngularHOne`. Limit edits in shared files to these two
proofs and imports. Coordinate any additional inputs via ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 4-5, 5 GB, worktree `~/Code/mhd_wt/X281`. Time limit
5 hours from 2026-12-16 19:49 EST.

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
