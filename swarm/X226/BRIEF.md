# Lean proof lane X226 · Algebraicity in the transverse kernel case

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X226`. Keep the vacuum project intact.

## Assignment

For statement 13, prove `Path.norm_algebraic` and `Path.tilt_algebraic`
in `QS/Proofs/TransverseInvPath.lean`. See [X204/result](../X204/result.md) and its
[referee report](../X204/REVIEW.md), including the references to the
original proofs and their reviews. Read X204/ROUTE and the X157 argument.
At a formal Taylor center establish the algebraic dependence required
to use one-variable places. Avoid assuming it during the proof. Inspect
the reusable results from the other pressure algebraicity arguments,
especially [X201 on moving arcs](../X201/result.md#reusable-points).
Preserve the constant solution and the moving end tests.

Use new modules with prefix `QS/Proofs/TransverseAlg`.
Preserve the existing proofs, the other named targets, the witnesses
and all existing generators. If several lanes are needed, derive the
targets from precise smaller lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X226 check.sh`, commit named
files and use `swarm/sw sync X226` for the lane files.

## Setup

Astra xhigh, 0-1, 5 GB, worktree `~/Code/mhd_wt/X226`. Time limit
5 hours from 2026-12-15 07:04 EST.
