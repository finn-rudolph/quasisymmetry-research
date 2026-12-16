# Lean proof lane X229 · Pole classes and mixtures in the pressure equations

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X229`. Keep the vacuum project intact.

## Assignment

For statement 21, prove `spin_lift`, `spin_test`, `half_residual` and `finite_mixture`
in `QS/Proofs/ParticularPlacePole.lean`. See [X200/result](../X200/result.md) and its
[referee report](../X200/REVIEW.md), including the references to the
original proofs and their reviews. Use X151 J, K and P and preserve the
independence of the limits where needed. If the four steps require
separate lanes, move the remaining targets into independent modules
for those lanes and document the interfaces.

X220 is proving the local spin correction in the same statement.
See the proof at `7f75351` and notes at `c65ec9f`, and the direct
expansion in `4e5c76f` for the different clock case. Reuse earlier
arguments when applicable. Tell ORCH before importing unmerged files.
Keep the local assumptions of each argument distinct.

Use new modules with prefix `QS/Proofs/PlaceMixture`.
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
`swarm/sw sync X229` for the lane files.

## Setup

Astra xhigh, 14-15, 5 GB, worktree `~/Code/mhd_wt/X229`. Time limit
5 hours from 2026-12-16 12:05 EST.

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
