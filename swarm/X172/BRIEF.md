# Lean statement lane X172 · From leafwise angles to the angular action

Read `rules/lean/STATEMENT_LANE.md`, `lean/README.md` for conventions and
[the pressure build guide](../../lean-pressure/README.md). In this worktree the
project is `lean-pressure/` and the command is `swarm/sw lean-pressure X172`.
Keep `lean/` intact. The two builds are independent.

## Assignment

Implement assignment C on the reviewed definitions of X171.

| Companion | Name | Sources |
|---|---|---|
| 01 | `QS.JointBoozerAtlas` | [5a3f3149](../../knowledge/graph/5a3f3149.md), X162/geometry §1, X145/surface §1, Q5 §1 |
| 02 | `QS.RegularAngularAction` | [5a3f3149](../../knowledge/graph/5a3f3149.md), X162/geometry §1, S6 lines 47–83 |
| 03 | `QS.AngularDefect` | [5a3f3149](../../knowledge/graph/5a3f3149.md), [a2d18233](../../knowledge/graph/a2d18233.md), X162/geometry §§1–2, X165/fields §§1,6, X164/audit |

Use the plan's checks for the regular band, action, covector average and
compatibility with 33–35. Trace the chain from the actual assumptions of 41.
Record which hypotheses each step supplies, including at zero phase speed.
Consult the [public contract](../../rounds/R24/formalization/README.md) and
the X171 review before choosing the new definitions.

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
`swarm/sw lean-pressure X172 check.sh`. Commit named project files in your
worktree and use `swarm/sw sync X172` for the lane. Leave the worktree clean.
A fresh Fable reviewer will reconstruct the mathematics from the Lean sources
before seeing the English or the assignment.

## Setup

Astra xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/X172`. Time limit
4 hours from 2026-12-14 01:29 EST.
