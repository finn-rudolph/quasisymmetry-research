# Lean statement lane X178 · The particular branch of the pressure equations

Read `rules/lean/STATEMENT_LANE.md`, `lean/README.md` for conventions and
[the pressure build guide](../../lean-pressure/README.md). In this worktree the
project is `lean-pressure/` and the command is `swarm/sw lean-pressure X178`.
Keep `lean/` intact. The two builds are independent.

## Assignment

State the four mathematical steps on the particular branch, using 19
and its frozen disk and pressure definitions. See [X175](../X175/result.md),
its REVIEW and the [plan](../../rounds/R24/formalization/implementation.md).
The companion register fixes the intended hypotheses, scope and exceptional
cases. Audit the transitions between the local algebraic conclusions,
the differential conditions and their downstream physical applications.

| Companion | Name | Sources |
|---|---|---|
| 20 | `QS.ParticularAlgebraicity` | [158f9204](../../knowledge/graph/158f9204.md), [40380b5f](../../knowledge/graph/40380b5f.md), X153/theorem and cited arguments, X152/cubic, both reviews |
| 21 | `QS.ParticularPlaces` | [8760daf8](../../knowledge/graph/8760daf8.md), X151/algebraic_rigidity and sources, X151/REVIEW §§2–4, X87 |
| 22 | `QS.ParticularConics` | [3a5e47e5](../../knowledge/graph/3a5e47e5.md), X151/level5 and REVIEW §5 |
| 23 | `QS.QuarticRigidity` | [b2332274](../../knowledge/graph/b2332274.md), [121e6f10](../../knowledge/graph/121e6f10.md), X85/constant_curvature, X151/ellipses, quartic, closed and REVIEW §§5–6 |

Preserve any changes of clock or units explicitly. Include examples or
lower-level witnesses for impossible cases as in the plan. Keep proof
certificates and the particular computational representation out of the
definitions. The M200 pilot concerns only some rows in one regime. Do
not assume its extra conditions in the general theorem. Check the uses
in later companions before submitting your drafts.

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
`swarm/sw lean-pressure X178 check.sh`. Commit named project files in your
worktree and use `swarm/sw sync X178` for the lane. Leave the worktree clean.
A fresh Fable reviewer will reconstruct the mathematics from the Lean sources
before seeing the English or the assignment.

## Setup

Astra xhigh, 0-3, 4 GB, worktree `~/Code/mhd_wt/X178`. Time limit
5 hours from 2026-12-14 06:39 EST.
