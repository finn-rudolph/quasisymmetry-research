# Lean proof lane M199 · A force-free filling with varying current multiplier

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` via
`swarm/sw lean-pressure M199`. Keep `lean/` intact.

## Assignment

Prove the frozen `QS.ForceFreeProfile_witness` in
`QS/Proofs/ForceFreeProfile_witness.lean`. Use the
[example in the English statement](../../lean-pressure/statements/ForceFreeProfile.md#witnesses),
[X171's construction and exact checks](../X171/result.md#witness-obligations-and-elementary-checks),
[X171's review](../X171/REVIEW.md#witnesses) and [M192's proved witnesses](../M192/result.md).
See the [contract](../../rounds/R24/formalization/README.md) and
[9bf982ee](../../knowledge/graph/9bf982ee.md) for the role of the test.

Give a complete realization of the frozen hypotheses, including the actual
leaf charts. Reuse sound general lemmas in M192 and M194. The witness is
existential. Explain any change of realization from the English description.
Use no rigidity conclusion or force-free profile theorem. Leave the public
theorem proofs to separate lanes. All small proofs within this assignment
are allowed. Put new supporting modules under the prefix `ForceFreeExample`.
Keep all frozen files and other lanes' work intact.

Run `swarm/sw lean-pressure M199 check.sh`, commit named files and
use `swarm/sw sync M199` for the lane files.

## Setup

Opus xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/M199`. Time limit
5 hours from 2026-12-14 05:11 EST.
