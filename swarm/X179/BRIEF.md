# Lean statement lane X179 · Active clock, curve exclusion and first cubic

Read `rules/lean/STATEMENT_LANE.md`, `lean/README.md` for conventions and
[the pressure build guide](../../lean-pressure/README.md). In this worktree the
project is `lean-pressure/` and the command is `swarm/sw lean-pressure X179`.
Keep `lean/` intact. The two builds are independent.

## Assignment

State the three steps on the active clock branch. Start with the reviewed
definitions of [19](../../lean-pressure/statements/PressureRows.md) and
the reviewed work for 20. Read the [field library plan](../../rounds/R24/formalization/implementation.md#field-library)
and the register for the intended scope and use at 29. Make the interfaces
fit the actual input equations and the exceptional cases in the reviews.

| Companion | Name | Sources |
|---|---|---|
| 24 | `QS.ActiveClockField` | [2831fc81](../../knowledge/graph/2831fc81.md), X152/algebraic D, X162/fields §1, X152/REVIEW |
| 25 | `QS.ClockCurveExclusion` | [aaa773f7](../../knowledge/graph/aaa773f7.md), X152/theorem R, all arguments listed for 25 in the register, and X152/REVIEW R |
| 26 | `QS.CubicFirstExclusion` | [dca0c785](../../knowledge/graph/dca0c785.md), X152/cubic, X162/REVIEW item 7 |

Check Taylor data versus identities of smooth functions, which levels and
harmonics are used, and the passage from local algebra to the application
in 29. Give lower-level witnesses for exclusions and check all signs and
choices of real and complex coordinates. Put representation-specific
algebra and valuation tools in the list of proof obligations.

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
`swarm/sw lean-pressure X179 check.sh`. Commit named project files in your
worktree and use `swarm/sw sync X179` for the lane. Leave the worktree clean.
A fresh Fable reviewer will reconstruct the mathematics from the Lean sources
before seeing the English or the assignment.

## Setup

Astra xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/X179`. Time limit
5 hours from 2026-12-14 07:46 EST.
