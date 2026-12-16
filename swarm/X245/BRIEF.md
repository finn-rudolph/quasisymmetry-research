# Lean proof lane X245 · The two final harmonic filters

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X245`. Keep the vacuum project intact.

## Assignment

For statement 25, prove `Half.filter` and `Matched.filter`
in `QS/Proofs/ClockCurveExclusionFilters.lean`. See [X211/result](../X211/result.md) and its
[referee report](../X211/REVIEW.md), including the references to the
original proofs and their reviews. Use X152 A and items 21–22
of the review. Check the actual forced rows and preserve both
phases. Justify every cancellation and isolate any remaining finite
comparisons with precise inputs.

For the shared row identities see `git show 027ae49:swarm/X257/inputs.md`
and X257's latest notes. X257 is already proving the common identities.
Identify which you can use and ask ORCH early to stage any needed files.
Preserve the distinction between an equation on an interval and its
Taylor series at one center. Start on the harmonic argument independently.

Use new modules with prefix `QS/Lib/ClockHarmonic`.
Preserve the existing proofs, the other named targets, the witnesses
and all existing generators. If several lanes are needed, derive the
targets from precise smaller lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Follow [pressure proof checks](../../lean-pressure/README.md#proof-checks)
in place of the generic end check. Build affected targets with cached
dependencies, check their axioms and report the results. ORCH runs
the combined package audit. Commit named files and use
`swarm/sw sync X245` for the lane files.

## Setup

Astra xhigh, 8-11, 5 GB, worktree `~/Code/mhd_wt/X245`. Time limit
5 hours from 2026-12-16 13:17 EST.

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
