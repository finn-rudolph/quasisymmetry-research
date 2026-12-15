# Lean proof lane X235 · Check the full axiom dependencies of the pressure proofs

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X235`. Keep the vacuum project intact.

## Assignment

Check all 44 main and 44 witness proof roots independently of the
precomputed axiom summaries. Read [X230's review](../X230/REVIEW.md),
including the Ring comparison and both tests. Inspect what this
pinned Lean version does. Give an exact, reproducible traversal
of the checked types and bodies, including imported dependencies
and cycles. Check the relevant declaration kinds, mutual definitions,
private names and possible ambiguities. Justify how you obtain complete
closures and handle an unresolved dependency. Keep these checks
separate from the standard package test and kernel replay.

Compare the roots with the ordinary check on the same sources.
Reproduce the positive and negative controls. If an apparently
proved theorem depends on an unfinished proof or a forbidden axiom,
report it immediately with the dependency chain. Explain any other
discrepancies. Give runnable commands, a concise audit summary,
resource usage and precise limits on coverage.

Keep the work in `swarm/X235/` or untracked scratch. Preserve both
projects, checkers, generated proofs and all settings. Use local
resource limits and the shared lock for expensive full-package
tests. If needed, test the critical cases locally, prepare the
full check for cluster execution and report what remains.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X235 check.sh`, commit named
files and use `swarm/sw sync X235` for the lane files.

## Setup

Astra xhigh, 2-3, 5 GB, worktree `~/Code/mhd_wt/X235`. Time limit
5 hours from 2026-12-15 06:44 EST.
