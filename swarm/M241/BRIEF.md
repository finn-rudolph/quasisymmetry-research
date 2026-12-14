# Lean proof lane M241 · Rotation near a circular magnetic axis

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M241`. Keep the vacuum project intact.

## Assignment

Prove [40](../../lean-pressure/statements/CircleRotation.md)
`QS.CircleRotation.proof` in `QS/Proofs/CircleRotation.lean`.
Read [the handoff](../X185/result.md), [the review](../X185/REVIEW.md),
X184 on the three inputs 36–38 and X162 and X164 as cited in 40.
Check the interface tests for both orientations and all three ranks.

Work from the frozen inputs, keeping each open premise explicit before
applying the proof terms. Include the alternatives of dense nonzero
speed and open resonant intervals. Prove agreement on the axis
and an entire tube of full leaves, including the sign of the normal.
Leave the proof of 39 to a separate lane. It must be independent of 40.
Use new modules prefixed `CircleTube` and leave all consumers unchanged.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M241 check.sh`, commit named
files and use `swarm/sw sync M241` for the lane files.

## Setup

Opus xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/M241`. Time limit
5 hours from 2026-12-14 16:00 EST.
