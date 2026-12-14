# Lean proof lane M202 · From the joint atlas to a free circle action

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Use `lean-pressure/` via
`swarm/sw lean-pressure M202`. Keep `lean/` intact.

## Assignment

Prove frozen [companion 02](../../lean-pressure/statements/RegularAngularAction.md)
in `QS/Proofs/RegularAngularAction.lean`. The sources are
[5a3f3149](../../knowledge/graph/5a3f3149.md), X162/geometry §1 and REVIEW,
X164/audit §1, S6 lines 47–83 and [Q5 §1](../../rounds/R22/strategy/REVIEW.md).
Use X172/result and REVIEW, M196/result and REVIEW, the chart library and
the [plan](../../rounds/R24/formalization/implementation.md#flows-and-action).

You may use 01 as frozen via `QS.JointBoozerAtlas.proof`, even while its
own flow lemma is open. Record dependencies on unfinished lemmas separately
from any newly open step. Account for the global sign, the regular interval
and the zero-speed cases. Check against the input used in 03 and 04.
Leave the example proofs to a separate lane. All small proofs in scope
are allowed. Name helper modules with the prefix `RegularAction`. Do not
alter any frozen module or the proof of 01.

Run `swarm/sw lean-pressure M202 check.sh`, commit named files and use
`swarm/sw sync M202` for the lane files.

## Setup

Opus xhigh, 4-7, 4 GB, worktree `~/Code/mhd_wt/M202`. Time limit
5 hours from 2026-12-14 05:09 EST.
