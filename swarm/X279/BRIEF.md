# Lean proof lane X279 · The two second-pair windows in 28

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X279`.

## Assignment

For [28](../../lean-pressure/statements/IndependentClockExclusion.md)
prove `Site.half_window` and `Site.full_window` in
[Projection](../../lean-pressure/QS/Proofs/IndependentClockExclusionProjection.lean).
See [X165](../X165/second.md), [X214’s route](../X214/slow.md#4-and-5--second-pair-square),
[the review](../X214/REVIEW_1.md#five-local-admissions),
[X260’s support bounds](../X260/result.md#entry-point) and
[X269’s column equations](../X269/result.md#for-the-three-window-proofs).
The two first-order columns and 27 are proved in this tree.

First test X277’s proposed full-speed support shortcut in
`git show 183e323:swarm/X277/NOTES.md`. Check the borderline term
before relying on the shortcut. Extract the two square responses
from the actual series. Check the
weights, both source terms, the possible constant part of the logarithm
and the normalization in the log-square coefficient. Reuse common steps
where applicable. Coordinate shared support or log lemmas with the
opposite-polarization work in X277 via ORCH. Use new modules beginning
`QS.Lib.ClockSquare` or `QS.Proofs.ClockSquare`. Only edit the assigned
lemmas and imports in Projection.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 0-1, 5 GB, worktree `~/Code/mhd_wt/X279`. Time limit
5 hours from 2026-12-16 20:43 EST.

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
