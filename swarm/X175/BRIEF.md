# Lean statement lane X175 · From a definite Hessian to the pressure equations

Read `rules/lean/STATEMENT_LANE.md`, `lean/README.md` for conventions and
[the pressure build guide](../../lean-pressure/README.md). In this worktree the
project is `lean-pressure/` and the command is `swarm/sw lean-pressure X175`.
Keep `lean/` intact. The two builds are independent.

## Assignment

Implement the disk part of assignment F using the reviewed definitions
of X171, X172 and X174.

| Companion | Name | Sources |
|---|---|---|
| 17 | `QS.DefiniteBoozerDisk` | [75fd8d98](../../knowledge/graph/75fd8d98.md), [b29712d1](../../knowledge/graph/b29712d1.md), X162/geometry §4, X162/disk §1, Q5 §4a |
| 18 | `QS.RadialTransport` | [75fd8d98](../../knowledge/graph/75fd8d98.md), [b29712d1](../../knowledge/graph/b29712d1.md), X162/disk §§1–2, X162/force_free, X164/REVIEW |
| 19 | `QS.PressureRows` | [b29712d1](../../knowledge/graph/b29712d1.md), X162/disk §3, cartesian.py and terminal.py, X152/REVIEW and X28 H0–H6 |

Read [the design for the finite equations](../../rounds/R24/formalization/implementation.md#mathematical-producer-and-consumers).
Check the dictionary against X151, X152 and each proposed application of P6.
Make precise which mathematical equations are obtained from physical data
and which hypotheses the algebraic arguments will have to use. Read the
[M190 pilot](../M190/result.md) for the remaining derivation. A proof must
establish that the inputs really come from the model. The encoding and
optimization of large certificates should be freely replaceable. Ensure
that changing or removing every pilot table cannot affect the statement.
Record any representational difficulty and the required proof obligations.

## Decisions

All three statements and their definitions receive careful review. Write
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
`swarm/sw lean-pressure X175 check.sh`. Commit named project files in your
worktree and use `swarm/sw sync X175` for the lane. Leave the worktree clean.
A fresh Fable reviewer will reconstruct the mathematics from the Lean sources
before seeing the English or the assignment.

## Setup

Astra xhigh, 0-3, 4 GB, worktree `~/Code/mhd_wt/X175`. Time limit
5 hours from 2026-12-14 03:33 EST.
