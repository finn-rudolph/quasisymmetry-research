# Lean proof lane M204 · Periodic moment rigidity

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M204`. Keep the vacuum project intact.

## Assignment

Prove frozen [companion 10](../../lean-pressure/statements/PeriodicMomentRigidity.md)
and its witness in the corresponding `QS/Proofs/` files.
Use [68049543](../../knowledge/graph/68049543.md), X156/rigidity and
REVIEW, X173/result and REVIEW, X176/result and REVIEW, and the
[implementation plan](../../rounds/R24/formalization/implementation.md).
The passage from a physical filling to these data is a separate step.
Keep the full freedom of the frozen hypotheses. Include every degenerate
case covered by the statement, especially a constant forcing polynomial.

Aim for a complete proof, with named reusable lemmas. Check the downstream
use of your results in the rank-zero and binormal arguments. Keep helper
modules under the prefix `PeriodicMoment`. Leave 09 and 11 to separate lanes.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M204 check.sh`, commit named
files and use `swarm/sw sync M204` for the lane files.

## Setup

Opus xhigh, 4-7, 4 GB, worktree `~/Code/mhd_wt/M204`. Time limit
5 hours from 2026-12-14 05:39 EST.
