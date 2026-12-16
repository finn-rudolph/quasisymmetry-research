# Lean proof lane X257 · Shared disk rows on the clock curve

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X257`. Leave the vacuum project intact.

## Assignment

For [statement 25](../../lean-pressure/statements/ClockCurveExclusion.md),
prove the shared row identifications needed by
[X241’s nine calculations](../X241/certificates.md). Start with
[the referee’s common calculation](../X241/REVIEW_1.md#shared-work-still-to-certify).
Read the qualification for A, the shorter calculation for C and the
sources and existing input identifications cited there.

Your first priority is the **unrestricted C₄₂ identity** shared by 21
and 25. Read the specific request and proposed interface in the first
paragraph after the status in `git show a7e27c7:swarm/X220/NOTES.md`.
X218 is available in this checkout. For X241 read the two linked files
above with `git show 1c6b2d9:swarm/X241/REVIEW_1.md` and
`git show 1c6b2d9:swarm/X241/certificates.md`. The start of this work
can proceed independently of X241's integration.

Coordinate the precise statement and required tables early via NOTES.
I will pass this on to X220, which is handling the specific high weights
and downstream application. Give a commit for reuse as soon as possible.
Prioritize the common proof and one real use before considering Q₄. Avoid separate versions for each speed or sign. Preserve
the distinction between the equations at a center and identities on
an interval. Show how a later lane should specialize the result.
If there is a simpler way to supply the same consumers, take it.

All small proofs within scope are allowed. Add modules beginning
`QS/Lib/ClockDiskInput` or `QS/Proofs/ClockDiskInput`. Keep new large
checks separate from their applications. Preserve the existing
consumers, frozen files, generators and witnesses. Report the exact
scope, tests, any remaining obligations and where the result will be
used in A–D. Use targeted cached builds and axiom checks under the
pressure guide. Commit named files and sync the lane.

## Setup

Astra xhigh, 4-5, 5 GB, worktree `~/Code/mhd_wt/X257`. Time limit
5 hours from 2026-12-16 12:09 EST.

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
