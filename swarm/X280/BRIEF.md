# Lean proof lane X280 · The signed weight-seven comparison for 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X280`.

## Assignment

For [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
prove `QS.RankTransverse.V.Fast.Angle.Signed.seventh`.
Read the precise first test and handoff in
`git show 36e3fe6:swarm/X272/NOTES.md` and the target at
`git show 36e3fe6:lean-pressure/QS/Proofs/TransverseCenterResidual.lean`.
Use [X157](../X157/algebraic.md), [its rows](../X157/vrows.py),
[comparison](../X157/vcompare.py), [the corrections](../X204/correct.py)
and [X265’s signed lift](../X265/result.md). Confirm both signs,
the normalization of N and the surviving profile slots. Verify the
specialization on the actual V source, including both corrections.
Consider a common reduction with X265 before generating any new data.

X272 supplies the applications and the signed jets. X276 handles
the residual specialization after your comparison. Leave the other
proofs to those writers. Use new modules beginning
`QS.Lib.TransverseSeventh` or `QS.Proofs.TransverseSeventh`.
Edit only your theorem and imports in the shared interface. ORCH
supplies that interface before work on the proof.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 0-1, 5 GB, worktree `~/Code/mhd_wt/X280`. Time limit
5 hours from 2026-12-16 19:47 EST.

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
