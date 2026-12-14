# Lean statement lane X185 · Rotation at zero Hessian and the circular-core theorem

Read `rules/lean/STATEMENT_LANE.md`, `lean/README.md` for conventions and
[the pressure build guide](../../lean-pressure/README.md). In this worktree the
project is `lean-pressure/` and the command is `swarm/sw lean-pressure X185`.
Keep `lean/` intact. The two builds are independent.

## Assignment

Complete the circular-core implications in [the plan](../../rounds/R24/formalization/companions.md#rotation-independently-of-the-circle-tests).
Read 03, 07, 32–33, 36–38 and their reviews. Use
[809fb40f](../../knowledge/graph/809fb40f.md) for both and
[b8cd0d0d](../../knowledge/graph/b8cd0d0d.md) for 39.

| Companion | Name | Sources |
|---|---|---|
| 39 | `QS.ZeroHessianRotation` | X168/orbit, amplitude, rotation, REVIEW and review/variants, X154/zero_hessian, flat, flat_record, flat_orbit, flat_frame, flat_dispersion, flat_modes and review/flat_audit |
| 40 | `QS.CircleRotation` | X162/geometry §5 and X154/REVIEW |

Use the reviewed shorter argument in X168 in the smooth case. Check
the assumptions left to discharge against X154. Keep the scope of 40
independent of the three proofs of circularity and verify how it fits
35 and 41. Audit zero speed on intervals and the dense alternative.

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
`swarm/sw lean-pressure X185 check.sh`. Commit named project files in your
worktree and use `swarm/sw sync X185` for the lane. Leave the worktree clean.
A fresh Fable reviewer will reconstruct the mathematics from the Lean sources
before seeing the English or the assignment.

## Setup

Astra xhigh, 2-3, 4 GB, worktree `~/Code/mhd_wt/X185`. Time limit
5 hours from 2026-12-14 14:09 EST.
