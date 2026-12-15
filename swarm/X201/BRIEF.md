# Lean proof lane X201 · Formal moving arcs of the mixed cubic

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X201`. Keep the vacuum project intact.

## Assignment

Prove `QS.RankMixed.formal_moving_arc` in
`QS/Proofs/RankMixedRows.lean` for [14](../../lean-pressure/statements/BinormalMixedRigidity.md).
Read M232/result and its [review](../M232/REVIEW.md#formal_moving_arc),
X177 and X157, including the projection, surface and curve arguments.
Use X190's row work. Keep the generality of `FormalMovingArc`.
Report what the remaining dependencies of 14 are after your work.

Use new modules prefixed `QS/Proofs/MixedArc` or `QS/Lib/MixedArc`.
Preserve all other row proofs, existing data and the witness. If
multiple lanes are needed, prove the implication from precise smaller
lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X201 check.sh`, commit named
files and use `swarm/sw sync X201` for the lane files.

## Setup

Astra xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/X201`. Time limit
5 hours from 2026-12-15 02:03 EST.
