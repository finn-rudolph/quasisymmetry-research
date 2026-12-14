# Lean statement lane X183 · Zero pairing and propagation of one rotation

Read `rules/lean/STATEMENT_LANE.md`, `lean/README.md` for conventions and
[the pressure build guide](../../lean-pressure/README.md). In this worktree the
project is `lean-pressure/` and the command is `swarm/sw lean-pressure X183`.
Keep `lean/` intact. The two builds are independent.

## Assignment

Continue X182 on regular bands. Read its review, the existing statements
03 and 31–33, and the [plan](../../rounds/R24/formalization/companions.md#rotation-independently-of-the-circle-tests).
Use the same definitions and hypotheses where applicable.

| Companion | Name | Sources |
|---|---|---|
| 34 | `QS.ZeroPairingJoin` | [776ed0e6](../../knowledge/graph/776ed0e6.md), X155/continuation §§1–5, determinant, geometry and REVIEW §§1–5 |
| 35 | `QS.PropagateRotation` | [22ddbfcd](../../knowledge/graph/22ddbfcd.md), X155/continuation §5 and REVIEW §6, X162/geometry §5 |

Audit flatness, the sides of the collar, the allowable zero sets, and
the use of the same rotation through the whole connected interval. Keep
the local continuation with nonzero pairing independently accessible.
Check the uses of 35 in the public statements and their proofs.

## Decisions

Both statements and their definitions receive careful review. Write
paper-quality English first in `statements/<Name>.md`. Use the proposed names
in `QS/Statements/<Name>.lean`, with proof stubs in `QS/Proofs/`. State the
required witnesses. Small proofs are limited to elementary checks of definitions.
Keep mathematical proofs for Opus. Keep certificate data and proof code out
of the statements and their imports. Respect every frozen row.

Use the [companion register](../../rounds/R24/formalization/companions.md)
and [implementation plan](../../rounds/R24/formalization/implementation.md).
S6 means [strategy.tex](../../rounds/R22/strategy/strategy.tex) and Q5 its
[review](../../rounds/R22/strategy/REVIEW.md). Read the cited reviews and
X164/audit for scope, including constant pressure. Put the quantifier audit,
encoding choices, ambiguities and checks that each downstream application can
supply the inputs in your report.

Run `python3 lean-pressure/interfaces.py --files` and
`swarm/sw lean-pressure X183 check.sh`. Commit named project files in your
worktree and use `swarm/sw sync X183` for the lane. Leave the worktree clean.
A fresh Fable reviewer will reconstruct the mathematics from the Lean sources
before seeing the English or the assignment.

## Setup

Astra xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/X183`. Time limit
5 hours from 2026-12-14 12:11 EST.
