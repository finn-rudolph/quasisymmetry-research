# Lean statement lane X184 · Formal rotation and the two binormal tests

Read `rules/lean/STATEMENT_LANE.md`, `lean/README.md` for conventions and
[the pressure build guide](../../lean-pressure/README.md). In this worktree the
project is `lean-pressure/` and the command is `swarm/sw lean-pressure X184`.
Keep `lean/` intact. The two builds are independent.

## Assignment

Work on the circular-core implications in [the plan](../../rounds/R24/formalization/companions.md#rotation-independently-of-the-circle-tests).
Read the frozen data for 03, 05–08 and X182's definitions of a rotation.
Use [809fb40f](../../knowledge/graph/809fb40f.md) for the three results.

| Companion | Name | Sources |
|---|---|---|
| 36 | `QS.FormalRotation` | X154/circle, X154/REVIEW §1 |
| 37 | `QS.BinormalTraceRotation` | X154/continuation §§1–4, X154/REVIEW §2 |
| 38 | `QS.BinormalKernelRotation` | X154/rank_one, X154/REVIEW §3 |

Audit the dense-set condition, vanishing to all orders, and the
neighborhood where equality is concluded in each application to 40.
Distinguish 38 from 14–15. Check orientation and period conventions
against 32–35. Identify any shared definitions required in 39.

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
`swarm/sw lean-pressure X184 check.sh`. Commit named project files in your
worktree and use `swarm/sw sync X184` for the lane. Leave the worktree clean.
A fresh Fable reviewer will reconstruct the mathematics from the Lean sources
before seeing the English or the assignment.

## Setup

Astra xhigh, 2-3, 4 GB, worktree `~/Code/mhd_wt/X184`. Time limit
5 hours from 2026-12-14 12:53 EST.
