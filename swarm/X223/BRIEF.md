# Lean proof lane X223 · The boundary curve for transcendental norm

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X223`. Keep the vacuum project intact.

## Assignment

For statement 20, prove `fast_branch`
in `QS/Proofs/ParticularAlgSurface.lean`. See [X199/result](../X199/result.md) and its
[referee report](../X199/REVIEW.md), including the references to the
original proofs and their reviews. Use X153 P, S, F and X158 §§2–3.
Construct the frame at a suitable boundary component, accounting for
exceptional directions, the field and nondivisibility. Keep the
geometric proof separate from any polynomial checks. Leave the
finite comparison lemmas in this file for a later lane.

Use new modules with prefix `QS/Proofs/AlgFastBranch`.
Preserve the existing proofs, the other named targets, the witnesses
and all existing generators. If several lanes are needed, derive the
targets from precise smaller lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X223 check.sh`, commit named
files and use `swarm/sw sync X223` for the lane files.

## Setup

Astra xhigh, 6-7, 5 GB, worktree `~/Code/mhd_wt/X223`. Time limit
5 hours from 2026-12-15 06:12 EST.
