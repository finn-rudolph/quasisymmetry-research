# Lean proof lane X260 · Coefficient bounds in the slow branch of 28

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X260`.

## Assignment

For [statement 28](../../lean-pressure/statements/IndependentClockExclusion.md)
prove the common support bounds needed by the five slow comparisons in
[Projection](../../lean-pressure/QS/Proofs/IndependentClockExclusionProjection.lean).
Use [X255's application and checked example](../X255/result.md#consumer),
[X214's support argument](../X214/slow.md#logarithms-and-support),
[the review, points 4 and 5](../X214/REVIEW_1.md#what-the-follow-up-must-prove)
and their mathematical sources, especially [X161](../X161/matrix.md).
Use the frozen dependencies as stated.

First target the exclusion of negative powers at positive Z degree for
the actual unknowns. Keep both places and the logarithmic terms. Check
which lower bounds are available before multiplying or truncating series.
Include the order-zero and zero-spin cases as far as possible. Look for
a shared proof using the existing minors. Test the result on a real
`ChartAt` input early and identify precisely what the two column proofs
and three subsequent comparisons can use. A shorter proof is welcome.

Use new modules beginning `QS/Lib/IndependentClockSupport` or
`QS/Proofs/IndependentClockSupport`. Leave the five consumers to follow-up
work. Preserve frozen files, existing generators, ordinary branch and
witnesses. All small proofs in scope are allowed. Follow the pressure
guide for targeted builds and axiom checks. Flag mathematical problems
promptly. Commit named files and sync the lane.

## Setup

Astra xhigh, 4-5, 4 GB, worktree `~/Code/mhd_wt/X260`. Time limit
5 hours from 2026-12-16 14:47 EST.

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
