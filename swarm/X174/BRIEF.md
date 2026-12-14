# Lean statement lane X174 · The action on the axis and the Hessian ranks

Read `rules/lean/STATEMENT_LANE.md`, `lean/README.md` for conventions and
[the pressure build guide](../../lean-pressure/README.md). In this worktree the
project is `lean-pressure/` and the command is `swarm/sw lean-pressure X174`.
Keep `lean/` intact. The two builds are independent.

## Assignment

Continue on the frozen definitions and statements of X171 and X172.

| Companion | Name | Sources |
|---|---|---|
| 04 | `QS.AxialStrength` | [5a3f3149](../../knowledge/graph/5a3f3149.md), X162/geometry §2, Q5 §2a, S6 appendix C |
| 05 | `QS.CoreActionExtension` | [5a3f3149](../../knowledge/graph/5a3f3149.md), X162/geometry §2 and REVIEW item 2, S6 appendix C |
| 06 | `QS.PrimitiveRanks` | [5a3f3149](../../knowledge/graph/5a3f3149.md), [75fd8d98](../../knowledge/graph/75fd8d98.md), [fbde3d73](../../knowledge/graph/fbde3d73.md), [59416ee3](../../knowledge/graph/59416ee3.md), X162/geometry §3, X164/audit |
| 07 | `QS.SingularDefectBounds` | [a2d18233](../../knowledge/graph/a2d18233.md), X162/geometry §2 and REVIEW, X165/fields |

Consult [the X172 referee notes](../X172/REVIEW.md#for-the-proof-lanes)
for the application to the core. Check each input against the actual
conclusions of 01–03 and the hypotheses of 41. Trace the output to the
three rank branches. State precisely what is known on the axis, which
objects extend across it and the scope of the bounds. As in the contract,
work with smooth fields, including the case of constant pressure.

## Decisions

All four statements and their definitions receive careful review. Write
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
`swarm/sw lean-pressure X174 check.sh`. Commit named project files in your
worktree and use `swarm/sw sync X174` for the lane. Leave the worktree clean.
A fresh Fable reviewer will reconstruct the mathematics from the Lean sources
before seeing the English or the assignment.

## Setup

Astra xhigh, 0-3, 4 GB, worktree `~/Code/mhd_wt/X174`. Time limit
4 hours from 2026-12-14 02:36 EST.
