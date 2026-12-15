# Lean proof lane X227 · End behavior for a moving transverse kernel

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X227`. Keep the vacuum project intact.

## Assignment

For statement 13, prove the five remaining `Path` lemmas
in `QS/Proofs/TransverseInvTests.lean`. See [X204/result](../X204/result.md) and its
[referee report](../X204/REVIEW.md), including the references to the
original proofs and their reviews. Read X204/ROUTE and the X157 material.
Use the exact hypotheses for the two ends. Check the exceptional
exponents and the quantifiers in the lift. Take account of corrected
normalizations and the existing finite tests. If needed split the
remaining unproved tests into independent downstream modules for
separate follow-ups. Leave TransverseInvPath untouched.

Use new modules with prefix `QS/Proofs/TransverseEnd`.
Preserve the existing proofs, the other named targets, the witnesses
and all existing generators. If several lanes are needed, derive the
targets from precise smaller lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X227 check.sh`, commit named
files and use `swarm/sw sync X227` for the lane files.

## Setup

Astra xhigh, 8-11, 5 GB, worktree `~/Code/mhd_wt/X227`. Time limit
5 hours from 2026-12-15 08:35 EST.

Use incremental checks. No clean local builds. Use judgment around
64 GB peak memory. If a larger peak looks hard to reduce, alert ORCH
with measurements and options for the user before investing substantial
time. Apply simple time savings immediately if
they add no complexity. Leave major speed changes for final profiling.
Do not split to fit the workstation. For larger builds save the sources
and exact commands, commit your work, request the cluster run and
return PAUSED so the slot is free until that work can resume.
