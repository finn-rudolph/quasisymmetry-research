# Lean statement lane X180 · The independent clock and early transport pairs

Read `rules/lean/STATEMENT_LANE.md`, `lean/README.md` for conventions and
[the pressure build guide](../../lean-pressure/README.md). In this worktree the
project is `lean-pressure/` and the command is `swarm/sw lean-pressure X180`.
Keep `lean/` intact. The two builds are independent.

## Assignment

State the two steps of the independent-clock argument with the
definitions already reviewed for [19](../../lean-pressure/statements/PressureRows.md),
20 and 24–26. Read X175, X178 and X179's interface notes and their
reviews. Audit both the comparison of clock conventions and the uses
in 29. Check signs, quantifier order and all exceptional cases listed
in the companion register. Keep the full allowed data in the four rows.

| Companion | Name | Sources |
|---|---|---|
| 27 | `QS.IndependentClockDimension` | [c85d154f](../../knowledge/graph/c85d154f.md), X165/norm 1–126, 135–152 and X165/REVIEW_1 §1 |
| 28 | `QS.IndependentClockExclusion` | [f7336e11](../../knowledge/graph/f7336e11.md), [dd58d814](../../knowledge/graph/dd58d814.md), X161/theorem, rows, slopes, growing, slow, matrix and review, X165/high_spin, projection, second, endpoint, REVIEW_1 |

Use the shorter reviewed route in X165. Give lower-level witnesses as
per the plan. Check that the exact scope of the dimension result and
the exclusion can be read from the statements without assumptions about
the representation of a certificate or a prior finite calculation.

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
`swarm/sw lean-pressure X180 check.sh`. Commit named project files in your
worktree and use `swarm/sw sync X180` for the lane. Leave the worktree clean.
A fresh Fable reviewer will reconstruct the mathematics from the Lean sources
before seeing the English or the assignment.

## Setup

Astra xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/X180`. Time limit
5 hours from 2026-12-14 09:07 EST.
