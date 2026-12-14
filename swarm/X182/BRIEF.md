# Lean statement lane X182 · Resonant bands and continuation at nonzero pairing

Read `rules/lean/STATEMENT_LANE.md`, `lean/README.md` for conventions and
[the pressure build guide](../../lean-pressure/README.md). In this worktree the
project is `lean-pressure/` and the command is `swarm/sw lean-pressure X182`.
Keep `lean/` intact. The two builds are independent.

## Assignment

State the first two regular-band results in the rotation part of
[the plan](../../rounds/R24/formalization/companions.md#rotation-independently-of-the-circle-tests).
Read the existing statements 03, 08 and 31. Check the rotation convention
against 35, 40 and the public results, including orientation and the unit
period. Keep the scope local to the bands specified by the sources.

| Companion | Name | Sources |
|---|---|---|
| 32 | `QS.ResonantAzimuthal` | [b018fce0](../../knowledge/graph/b018fce0.md), S6 648–730, Q5 §§3a–b, [moments](../../rounds/R22/strategy/review/moments.md), X164/audit |
| 33 | `QS.NonzeroPairingJoin` | [22ddbfcd](../../knowledge/graph/22ddbfcd.md), S6 553–620, Q5 §5c, X162/geometry §5 |

Check carefully which of the two quantities called speed and pairing
may vanish in each result. Audit the exact local conclusions needed
in 35, 39 and 40. Use witness data that meet the relevant hypotheses.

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
`swarm/sw lean-pressure X182 check.sh`. Commit named project files in your
worktree and use `swarm/sw sync X182` for the lane. Leave the worktree clean.
A fresh Fable reviewer will reconstruct the mathematics from the Lean sources
before seeing the English or the assignment.

## Setup

Astra xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/X182`. Time limit
5 hours from 2026-12-14 11:09 EST.
