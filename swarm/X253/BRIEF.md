# Lean proof lane X253 · A meridian from the joint atlas

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X253`. Keep the vacuum project intact.

## Assignment

Implement the shorter topological proof proposed in X250's review,
section 3, for [42](../../lean-pressure/statements/PreferredHelicity.md).
Read that review and its referee report, the proof of 01 and the existing
`PreferredLeaf_meridian` and `PreferredRep_main` in
`QS/Proofs/PreferredHelicity.lean`. Verify the hypotheses, the signs
of the two windings and the topology of the projected loop.

The objective is the unchanged statement of 42, retaining all the
marking clauses. First check that the chart argument can be made
with precisely the available assumptions and no import cycle. If
successful, prove it in Lean and use it in the proof of 42. Keep the
independent planar result available outside the new proof's imports.
Preserve the old proof until the alternative checks. Keep the simplest
verified route if the alternative does not improve matters.

Work in `QS/Proofs/PreferredHelicity.lean` and modules prefixed
`QS/Proofs/PreferredAtlas`. Leave the general plane results, witnesses,
other companions and generated files alone. Include evidence that
the proof uses the intended dependencies.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Follow [pressure proof checks](../../lean-pressure/README.md#proof-checks)
in place of the generic end check. Build affected targets with cached
dependencies, check their axioms and report the results. ORCH runs
the combined package audit. Commit named files and use
`swarm/sw sync X253` for the lane files.

## Setup

Astra xhigh, 8-11, 5 GB, worktree `~/Code/mhd_wt/X253`. Time limit
5 hours from 2026-12-15 14:56 EST.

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
