# Lean proof lane M196 · Smooth joint Boozer charts

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Use `lean-pressure/` and
`swarm/sw lean-pressure M196`. Leave the vacuum project intact.

## Assignment

Prove the frozen companion 01, [JointBoozerAtlas](../../lean-pressure/statements/JointBoozerAtlas.md),
and its witness in the two corresponding `QS/Proofs/` files. Use the frozen
definitions of X171 and X172 and the proved witness material from M192.
The main sources are [5a3f3149](../../knowledge/graph/5a3f3149.md),
X162/geometry §1, X145/surface §1 and Q5 §1 in
[the strategy review](../../rounds/R22/strategy/REVIEW.md).
See X172/result and REVIEW, M192/result and the [plan](../../rounds/R24/formalization/implementation.md).

Prioritize self-contained lemmas on changes of chart and the primitive
phase line that the proof of 02 and the 02–03 witness proofs can reuse.
The other directions and the witness of 01 are also in scope. Plan for
the local smooth family as in the source. Use no later result assuming
this step. Keep all frozen files untouched. All small proofs within the
assignment are allowed. Keep helpers specific to this step in modules
prefixed `JointBoozer`. Document any port of general code, checking its
actual dependencies.

Write a precise account of the remaining lemmas if the proof needs
further work. Run `swarm/sw lean-pressure M196 check.sh`. Include actual
axiom status. Commit named project files and use `swarm/sw sync M196`.

## Setup

Opus xhigh, 4-7, 4 GB, worktree `~/Code/mhd_wt/M196`. Time limit
5 hours from 2026-12-14 03:16 EST.
