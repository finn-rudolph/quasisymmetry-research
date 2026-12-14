# Lean proof lane M248 · A planar meridian of winding one

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M248`. Keep the vacuum project intact.

## Assignment

Complete [42](../../lean-pressure/statements/PreferredHelicity.md) by
proving `QS.PreferredPlane_meridian`, the sole remaining lemma in
`QS/Proofs/PreferredHelicity.lean`. See [M238](../M238/result.md) and
its [referee's direct argument](../M238/REVIEW.md#mathematical-check).
Check the hypotheses on the domain, compactness and boundary against
the exact open lemma. No extra assumption about the interior of the
planar level is available.

Use the given winding convention. Limit changes to the missing proof,
its documentation and imports and new helper modules with prefix
`QS/Proofs/PlaneMeridian`. Retain the separation between the planar
argument and the change of marking. Report whether the entry point
for 42 is now free of open dependencies.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M248 check.sh`, commit named
files and use `swarm/sw sync M248` for the lane files.

## Setup

Opus xhigh, 14-15, 4 GB, worktree `~/Code/mhd_wt/M248`. Time limit
5 hours from 2026-12-14 17:32 EST.
