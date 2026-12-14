# Lean proof lane M195 · A closed curve with constant Frenet data

Read `rules/lean/PROOF_LANE.md`, the [pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Use the separate project `lean-pressure/`
through `swarm/sw lean-pressure M195`. Leave `lean/` intact.

## Assignment

Prove the frozen [companion 08](../../lean-pressure/statements/ClosedFrenetCircle.md),
`QS.ClosedFrenetCircle` and its witness `QS.ClosedFrenetCircle_witness`
in their matching `QS/Proofs/` files. Read
[9bf982ee](../../knowledge/graph/9bf982ee.md), X162/geometry §§3 and 5,
X162/REVIEW, [X173's report](../X173/result.md) and
[the statement referee's notes](../X173/REVIEW.md#for-the-graph-and-other-lanes).
Use X171's frozen Euclidean definitions and X173's Frenet definitions.
This branch has no physical equilibrium input.

Check the exact periodic, injective and orientation conclusions. Include
the constant-speed corollary. All small proofs within the assignment are
allowed. Put reusable auxiliary lemmas in files prefixed `Frenet` or
`ClosedFrenetCircle`. Keep other lanes' files and the frozen statements
unchanged. Record provenance and dependencies of any selective port.
Run `swarm/sw lean-pressure M195 check.sh` and report the actual axiom
status for both declarations. Commit named project files, and use
`swarm/sw sync M195` for the lane files.

## Setup

Opus xhigh, 4-7, 4 GB, worktree `~/Code/mhd_wt/M195`. Time limit
5 hours from 2026-12-14 02:55 EST.
