# Lean proof lane M210 · Analyticity of trajectories and first variations in magnetic time

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M210`. Keep the vacuum project intact.

## Assignment

Prove the frozen [31](../../lean-pressure/statements/MagneticTimeAnalytic.md)
`QS.MagneticTimeAnalytic.proof` in `QS/Proofs/MagneticTimeAnalytic.lean`.
Use [6102a54e](../../knowledge/graph/6102a54e.md), S6 622–646, Q5 §5d and
the smooth-data approach in the
[plan](../../rounds/R24/formalization/implementation.md#magnetic-time-without-schauder-estimates).
Read X173/result and its REVIEW. The theorem has no torus premise.
See M198 for reusable flow results. Preserve the generality of 31.

Prioritize the actual magnetic Taylor recurrences and their transfer to
a proof of 31 with explicit estimates. If the proof needs separate analysis
lanes, give precise interfaces for each and work out the application.
Use `MagneticTime*` as module prefix and separate any reusable library
from the final proof. Leave the witness for a different lane.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M210 check.sh`, commit named
files and use `swarm/sw sync M210` for the lane files.

## Setup

Opus xhigh, 14-15, 4 GB, worktree `~/Code/mhd_wt/M210`. Time limit
5 hours from 2026-12-14 07:47 EST.
