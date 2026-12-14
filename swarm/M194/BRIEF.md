# Lean proof lane M194 · The angular defect identity

Read `rules/lean/PROOF_LANE.md`, the [pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. This lane works in `lean-pressure/`
with commands through `swarm/sw lean-pressure M194`. Keep the vacuum project
intact. Use the selective port policy in the [implementation plan](../../rounds/R24/formalization/implementation.md).

## Assignment

Prove the frozen [companion 03](../../lean-pressure/statements/AngularDefect.md),
`QS.AngularDefect`, in `QS/Proofs/AngularDefect.lean`. Sources are
[5a3f3149](../../knowledge/graph/5a3f3149.md),
[a2d18233](../../knowledge/graph/a2d18233.md), X162/geometry §§1–2,
X165/fields §§1 and 6, X164/audit and their reviews. Use the
[X172 report](../X172/result.md) and [referee notes](../X172/REVIEW.md#for-the-proof-lanes).
Follow assignment D of the plan. This result assumes the given action and
its listed facts. Check that zero phase speed and the solid extension
are covered exactly as stated.

Use the definitions frozen in X171 and X172. Work independently of
the existence proofs of 01 and 02 and all downstream results. Leave
witness proofs for another lane. All auxiliary proofs are allowed.
Give short reusable mathematical names to the intermediate results,
including any Euclidean calculus you need. Keep specific helpers in
`QS/Proofs/AngularDefect*.lean`. Document provenance and dependency checks
for any general calculus that is ported.

Use the full time as needed. If you cannot close the proof, leave
the strongest coherent library and isolate precise smaller obligations in
the format prescribed by the proof rules. Run `swarm/sw lean-pressure M194 check.sh`.
Report the true transitive axiom status. Commit named project files and use
`swarm/sw sync M194` for your lane files.

## Setup

Opus xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/M194`. Time limit
5 hours from 2026-12-14 02:47 EST.
