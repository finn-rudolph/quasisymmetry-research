# Lean proof lane M245 · Low degree identities for the binormal mixed case

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M245`. Keep the vacuum project intact.

## Assignment

Prove `QS.RankMixed.row20_identity` and then `row32_identity` in
`QS/Proofs/RankMixedRows.lean` for [14](../../lean-pressure/statements/BinormalMixedRigidity.md).
Start with [M232](../M232/result.md) and its [review](../M232/REVIEW.md#verdict-on-the-five-new-open-lemmas).
Read the cited row and generator checks and compare with X177, X157 and
the definitions of `RankOne.Data.row`. Keep the precise hypotheses on
the open set. See the review especially for the second derivative term
in the undivided identity.

Prefer helpers for the frozen recurrence that can be reused for 13
and 15. Name reusable results in the report. Limit edits to the two
proofs, their imports and supporting documentation, and new helper
modules prefixed `QS/Proofs/RankMixedLow` or `QS/Lib/RankRows`.
Avoid changes to generators or data. If a check is too large locally,
request the cluster test through the orchestrator.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M245 check.sh`, commit named
files and use `swarm/sw sync M245` for the lane files.

## Setup

Opus xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/M245`. Time limit
5 hours from 2026-12-14 16:50 EST.
