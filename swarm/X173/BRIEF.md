# Lean statement lane X173 · Closed curves, periodic moments and magnetic time

Read `rules/lean/STATEMENT_LANE.md`, `lean/README.md` for conventions and
[the pressure build guide](../../lean-pressure/README.md). In this worktree the
project is `lean-pressure/` and the command is `swarm/sw lean-pressure X173`.
Keep `lean/` intact. The two builds are independent.

## Assignment

Implement the independent part of assignment F.

| Companion | Name | Sources |
|---|---|---|
| 08 | `QS.ClosedFrenetCircle` | [9bf982ee](../../knowledge/graph/9bf982ee.md), X162/geometry §3, [overview](../../rounds/R24/Q1_proof_overview/Q1_proof_overview.tex) p. 5 |
| 10 | `QS.PeriodicMomentRigidity` | [68049543](../../knowledge/graph/68049543.md), X156/rigidity and X156/REVIEW |
| 31 | `QS.MagneticTimeAnalytic` | [6102a54e](../../knowledge/graph/6102a54e.md), S6 lines 622–646, Q5 §5d |

Keep these three branches independent. Check the uses of 08 in the different
rank cases, the periodic hypotheses supplied by 09 for 10, and the exact
conclusion about first variations used in continuation. Follow the plan
for which claims belong in each statement. The original research aim for
R24 imposes spatial analyticity. This formalization concerns the smooth
theorem, including constant pressure.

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
`swarm/sw lean-pressure X173 check.sh`. Commit named project files in your
worktree and use `swarm/sw sync X173` for the lane. Leave the worktree clean.
A fresh Fable reviewer will reconstruct the mathematics from the Lean sources
before seeing the English or the assignment.

## Setup

Astra xhigh, 4-7, 4 GB, worktree `~/Code/mhd_wt/X173`. Time limit
4 hours from 2026-12-14 02:18 EST.
