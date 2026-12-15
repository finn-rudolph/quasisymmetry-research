# Lean proof lane X189 · Local continuation by weighted estimates

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X189`. Keep the vacuum project intact.

## Assignment

Prove `QS.NonzeroJoin.carleman_unique_continuation` in
`QS/Proofs/NonzeroJoinCarleman.lean` for
[33](../../lean-pressure/statements/NonzeroPairingJoin.md). Start from
[M249](../M249/result.md) and [the referee](../M249/REVIEW.md), S6 lines
577–616 and Q5 §5c. Check that all localizations and both directions use
only the stated data. Preserve generality for reuse.

Separate the different estimates so that other proof writers can
contribute. If several lanes are needed, give the implication from
precise smaller lemmas and close as many as possible. Distinguish the
analytic estimates from the algebraic reduction and final absorption.
Use new helper modules prefixed `QS/Proofs/JoinCarleman`. Leave the
witness and other proofs of 33 untouched.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X189 check.sh`, commit named
files and use `swarm/sw sync X189` for the lane files.

## Setup

Astra xhigh, 2-3, 4 GB, worktree `~/Code/mhd_wt/X189`. Time limit
5 hours from 2026-12-14 20:36 EST.
