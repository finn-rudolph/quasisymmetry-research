# Lean proof lane M192 · The two explicit fillings

Read `rules/lean/PROOF_LANE.md`, the [pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. The project is `lean-pressure/`,
with commands through `swarm/sw lean-pressure M192`. Preserve `lean/` intact.

## Assignment

Prove the frozen `QS.AngularRigidity_witness_resonant` and
`QS.AngularRigidity_witness_varying` in the two corresponding
`QS/Proofs/<Name>.lean` files. Use the definitions frozen with X171.
The [English statements](../../lean-pressure/statements/AngularRigidity.md),
[designs in the plan](../../rounds/R24/formalization/README.md#scope-and-test-cases),
[X171 report](../X171/result.md) and the explicit
[reviewer constructions](../X171/REVIEW.md#witnesses) give the sources.
The goal is to test the assumptions of 41 with concrete fields and charts.
Use no rigidity conclusion as an input.

Work on the shared geometry, then prioritize completing the resonant test.
Put reusable auxiliary results in files prefixed `FillingExample` so the
remaining witnesses can use them. Leave the third, force-free witness and
all public theorem proofs to separate lanes. All proofs within this assignment
are allowed. Keep frozen definitions and statements, including the winding
sign, unchanged. Follow the plan's selective port policy for any general code.
Report any issue with a statement as soon as you see it.

Run `swarm/sw lean-pressure M192 check.sh`. Report which proofs close
without `sorryAx` and give precise remaining obligations. Commit named project
paths in the worktree and use `swarm/sw sync M192` for the lane files.

## Setup

Opus xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/M192`. Time limit
5 hours from 2026-12-14 02:09 EST.
