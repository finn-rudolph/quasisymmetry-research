# Lean proof lane X230 · Cost of auditing the pressure proof certificates

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X230`. Keep the vacuum project intact.

## Assignment

Measure the cost of the whole pressure project's Lean axiom and
open lemma audit on the current certificates. This is the large
post-build step of the pressure check. Candidate files include
the X209 quartic proofs, X204 transverse invariants and the long
dependency chains of the final theorem. Read the current checker
and the prior [benchmarks](../../rounds/R24/formalization/benchmarks.md).
Identify where the time and resident memory go and how costs scale.
Check whether repeated walks of proof terms and repeated disk reads
are important. Test any promising small change against the ordinary
check with matching inputs, including all declarations, every proof
status and the names of unfinished dependencies.

A prototype goes only in `swarm/X230/` or untracked scratch. Keep
the actual checks, their settings, both projects and every tracked
proof untouched. Never skip or weaken an axiom check. Include
reproduction commands and the precise limits of the measurements.
Allow for queue time, disk contention and a warm cache. Limit the
number of complete passes on the shared workstation. Use targeted
profiles where possible and defer large cluster-only measurements
when the cluster is unavailable. Report if no safe improvement is
evident.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X230 check.sh`, commit named
files and use `swarm/sw sync X230` for the lane files.

## Setup

Astra xhigh, 2-3, 5 GB, worktree `~/Code/mhd_wt/X230`. Time limit
5 hours from 2026-12-15 04:26 EST.
