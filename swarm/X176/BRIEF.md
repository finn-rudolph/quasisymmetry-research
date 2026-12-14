# Lean statement lane X176 · Periodic data and circularity at rank zero

Read `rules/lean/STATEMENT_LANE.md`, `lean/README.md` for conventions and
[the pressure build guide](../../lean-pressure/README.md). In this worktree the
project is `lean-pressure/` and the command is `swarm/sw lean-pressure X176`.
Keep `lean/` intact. The two builds are independent.

## Assignment

Implement the rest of the rank-zero branch of assignment F, with the
reviewed definitions of X171–X174.

| Companion | Name | Sources |
|---|---|---|
| 09 | `QS.ZeroHessianMoments` | [fa7660ff](../../knowledge/graph/fa7660ff.md), X156/moments lines 1–212, X156/REVIEW, [Q5 moments](../../rounds/R22/strategy/review/moments.md) |
| 11 | `QS.ZeroHessianCircle` | [fbde3d73](../../knowledge/graph/fbde3d73.md), X156/result and REVIEW, X162/geometry §3 |

Trace the data from 06 through 09 to the frozen 10 and from 08–10 to 11.
Use X173 and X174's reports and reviews. Check the signs, units, normalization,
moment subtractions, degenerate cases and hypotheses in the physical application.
Account for flat profiles. Include only what is needed for the smooth proof.
Check the witnesses against the exact hypotheses. Do not modify the earlier
statements or take an intermediate result as an additional hypothesis of the
public theorem.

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
`swarm/sw lean-pressure X176 check.sh`. Commit named project files in your
worktree and use `swarm/sw sync X176` for the lane. Leave the worktree clean.
A fresh Fable reviewer will reconstruct the mathematics from the Lean sources
before seeing the English or the assignment.

## Setup

Astra xhigh, 0-3, 4 GB, worktree `~/Code/mhd_wt/X176`. Time limit
5 hours from 2026-12-14 04:41 EST.
