# Lean proof lane X254 · The simplest passing checks for quartic transport

Read `rules/lean/PROOF_LANE.md`, [the Lean guide](../../lean/README.md)
and [the pressure guide](../../lean-pressure/README.md). Work in a private
worktree using `swarm/sw lean-pressure X254`.

## Assignment

Simplify the calculations used in the proof of
[23](../../lean-pressure/statements/QuarticRigidity.md).
Start at the [calculation index](../../lean-pressure/CALCULATIONS.md)
and the [publication review](../X252/result.md). Read X209 and its
review, X225 and the actual cluster checks and comparisons from X240.
Check that the inputs, guards and target identities match the current
sources before relying on those comparisons.

Prefer the simplest version that passes on an academic cluster. Remove
splitting done only for workstation memory. Try the direct kernel check
of each mathematical identity first. If a comparison stopped at a
diagnostic limit, request the ordinary large build. Use smaller steps
only where a real obstacle requires them. Retain distinct mathematical
lemmas as useful. The user permits a fresh implementation if simpler.
Preserve the existing mathematics and verified uses unless a better
route is actually proved. Leave the proposed X250 projection aside
unless a concrete obstacle arises and inform ORCH if it does.

## Comparison results

Start with the unambiguous moves and the generator repair. The two
endpoint trials are still running. Leave both endpoint choices open
until ORCH sends their results. Do not edit the X240 worktree. Use
`git show ef98fab:swarm/X240/result.md` for the first 98 comparisons.
For the clipped test see [the recorded result](../../rounds/R24/cluster_out/X240_clip/clip_33273070.txt).

Read `290067c:swarm/X240/NOTES.md` and the later X240 report for
the matched tests. The initial runs passed all 31 ranges, 14 columns,
the transfer calculation and the Half4 and Full5 corrections directly.
For Bound4 read `f5a6432:swarm/X240/NOTES.md` and the clip job result.
The unsuccessful comparison differentiated a term outside the
supported variables. Keep the existing truncation for Xl. For the two endpoints, use the full-length trials
33272142 and 33272146. The 1,000 second tests alone are inconclusive.
The verified split proofs are the baseline at X225 revision 5483043,
job 33144386. Preserve both applications during regeneration.

## Publication

Put bulky generated algebra and checks in `QS/Data/`, with short
applications in `QS/Proofs/`. Keep generators under `gen/`. Correct the
endpoint regeneration hazard in X252. Keep handwritten proof links safe.
Regenerate in scratch and verify that the final output is reproducible.
Keep natural units together. The user removed the project file size limit.
Update imports, draft data rows, hashes, commands and the index. Replace
only the superseded material for 23, after verifying the same targets.
Do not edit frozen files, historical reports or the vacuum project.

Check affected targets, tests and axioms per the pressure guide. Compare
the dependency lists before and after, including the three local checks
and the proof of 23. Preserve all external hypotheses, even if some are
still open. Supply the exact cached build commands to ORCH for large
runs. Do not rebuild the whole project or run the comparator.
Commit named paths and sync your lane. Report what changed, what was
verified and any remaining work.

## Setup

Astra xhigh, 6-7, 5 GB, worktree `~/Code/mhd_wt/X254`. Time limit
5 hours from 2026-12-16 13:41 EST.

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
