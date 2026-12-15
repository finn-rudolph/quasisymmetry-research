# Lean proof lane X225 · The three remaining half-speed equalities

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X225`. Keep the vacuum project intact.

## Assignment

For statement 23, prove `pu23_check`, `pv32_check` and `transferRemainder`
in the three `QS/Proofs/QuarticRigidityHalf` files named in X209/result. See [X209/result](../X209/result.md) and its
[referee report](../X209/REVIEW.md), including the references to the
original proofs and their reviews. Use X209’s exact regeneration
instructions on a scratch copy. Inspect the independent calculations
in the review. The goal is proofs of the three closed Boolean equations
in Lean. Split the large normal correction and the last Laurent reduction
into smaller certified checks, or use a more efficient verification
method. Measure the costs. Reproduce any new tables from code and
verify exact equality to the original targets. Consider M220’s method.
The cluster is under maintenance until the evening of 15 Dec. Report
specifically what still requires a larger machine, if anything.

Use new modules with prefix `QS/Proofs/QuarticRigidityHalfSplit`.
Preserve the existing proofs, the other named targets, the witnesses
and all existing generators. If several lanes are needed, derive the
targets from precise smaller lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X225 check.sh`, commit named
files and use `swarm/sw sync X225` for the lane files.

## Setup

Astra xhigh, 4-5, 5 GB, worktree `~/Code/mhd_wt/X225`. Time limit
5 hours from 2026-12-15 05:43 EST.
