# Lean statement lane X177 · The two kernels at rank one

Read `rules/lean/STATEMENT_LANE.md`, `lean/README.md` for conventions and
[the pressure build guide](../../lean-pressure/README.md). In this worktree the
project is `lean-pressure/` and the command is `swarm/sw lean-pressure X177`.
Keep `lean/` intact. The two builds are independent.

## Assignment

State the rank-one branch of Question 1 as a coherent group. The earlier
results are frozen. Use X173's constant Frenet and periodic moment statements
and X174's action and rank definitions. See their results and reviews.

| Companion | Name | Sources |
|---|---|---|
| 12 | `QS.RankOneDisk` | [f5853066](../../knowledge/graph/f5853066.md), X157/disk, X157/REVIEW §1, X162/geometry §3 |
| 13 | `QS.TransverseKernelRigidity` | [59416ee3](../../knowledge/graph/59416ee3.md), X157/transverse, algebraic, poles, bounded, fast, linear, REVIEW §§1–2 |
| 14 | `QS.BinormalMixedRigidity` | [59416ee3](../../knowledge/graph/59416ee3.md), X157/lproject, lsurface, lcurve, REVIEW §4 |
| 15 | `QS.BinormalSliceRigidity` | [59416ee3](../../knowledge/graph/59416ee3.md), X157/constant §§1–3, REVIEW §3, X162/geometry §2 |
| 16 | `QS.RankOneCircle` | [59416ee3](../../knowledge/graph/59416ee3.md), X157/result and REVIEW, X164/audit |

Verify the transfer from actual data to the corrected equations for each
kernel orientation. Use the reviewed source for the smooth slice argument
and its physical hypotheses. Check the scope of the algebraic parts and the
flat case. Track changes of units and signs through to the physical conclusion.
Compare 12 with the existing definitions for 17–19 while keeping the rank
branches distinct. Give actual witnesses where possible, following the
plan for impossible branches. If time is short, prioritize the interfaces
for 12, 13 and 14 and leave a precise account of anything still needed.

## Decisions

All five statements and their definitions receive careful review. Write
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
`swarm/sw lean-pressure X177 check.sh`. Commit named project files in your
worktree and use `swarm/sw sync X177` for the lane. Leave the worktree clean.
A fresh Fable reviewer will reconstruct the mathematics from the Lean sources
before seeing the English or the assignment.

## Setup

Astra xhigh, 0-3, 4 GB, worktree `~/Code/mhd_wt/X177`. Time limit
5 hours from 2026-12-14 05:32 EST.
