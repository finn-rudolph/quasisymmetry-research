# Lean proof lane M208 · Extension of the angular action across the magnetic axis

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M208`. Keep the vacuum project intact.

## Assignment

Prove the frozen [05](../../lean-pressure/statements/CoreActionExtension.md),
`QS.CoreActionExtension.proof` in `QS/Proofs/CoreActionExtension.lean`.
Use the frozen 04 via `QS.AxialStrength.proof`. See
[5a3f3149](../../knowledge/graph/5a3f3149.md), [X162 §2](../X162/geometry.md#2-crossing-the-core),
its REVIEW item 2, S6 Appendix C and Q5 §2a cited in the English,
[X174's review](../X174/REVIEW.md#for-the-proof-lanes) and
[the plan](../../rounds/R24/formalization/implementation.md#flows-and-action).
Read M203's report for reusable proofs. Preserve the distinction between
geometric winding here and the marking in 42.

Work on the main theorem. Save the separate witness for another lane.
Use the prefix `CoreAction*` for helper modules. Test the fit to 06 and
07. If the proof needs more lanes, expose useful intermediate theorems
and list what remains with their exact dependencies and sources.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M208 check.sh`, commit named
files and use `swarm/sw sync M208` for the lane files.

## Setup

Opus xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/M208`. Time limit
5 hours from 2026-12-14 06:40 EST.
