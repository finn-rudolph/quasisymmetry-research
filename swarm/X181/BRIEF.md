# Lean statement lane X181 · Rigidity at the sixth level and closure of the definite axis

Read `rules/lean/STATEMENT_LANE.md`, `lean/README.md` for conventions and
[the pressure build guide](../../lean-pressure/README.md). In this worktree the
project is `lean-pressure/` and the command is `swarm/sw lean-pressure X181`.
Keep `lean/` intact. The two builds are independent.

## Assignment

State the last two steps of the definite branch. Use the reviewed
companions 08 and 17–28 as appropriate. Read the writers' and
reviewers' downstream notes for those statements.

| Companion | Name | Sources |
|---|---|---|
| 29 | `QS.PressureP6Rigidity` | [b2332274](../../knowledge/graph/b2332274.md), [dca0c785](../../knowledge/graph/dca0c785.md), [e775be49](../../knowledge/graph/e775be49.md), [497c0ed0](../../knowledge/graph/497c0ed0.md), [f7336e11](../../knowledge/graph/f7336e11.md), X162/proof §3, X165/REVIEW_1 |
| 30 | `QS.DefiniteCircle` | [75fd8d98](../../knowledge/graph/75fd8d98.md), [9bf982ee](../../knowledge/graph/9bf982ee.md), X162/proof §§3–4 and REVIEW, X164/audit |

Check that 29 can take the data of 18 and 19 without assuming any of
the intermediate conclusions of the finite proof. Audit the case split
in the plan for smooth fields. Test that 30 can feed the same geometric
conclusion as the two singular ranks. Include witnesses and application
tests as in the companion register.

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
`swarm/sw lean-pressure X181 check.sh`. Commit named project files in your
worktree and use `swarm/sw sync X181` for the lane. Leave the worktree clean.
A fresh Fable reviewer will reconstruct the mathematics from the Lean sources
before seeing the English or the assignment.

## Setup

Astra xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/X181`. Time limit
5 hours from 2026-12-14 09:59 EST.
