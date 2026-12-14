# Lean proof lane M218 · A pole for a transcendental element

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M218`. Keep the vacuum project intact.

## Assignment

Prove `QS.MomentField.exists_order_pole` in
[MomentFieldPlace](../../lean-pressure/QS/Lib/MomentFieldPlace.lean)
as used in the two branches of the proof of
[10](../../lean-pressure/statements/PeriodicMomentRigidity.md). Read
[M212’s review of the place lemma](../M212/REVIEW.md#L70), its Mathlib
pointers, the [lane report](../M212/result.md#L29) and [X156 §§3–4](../X156/rigidity.md#L172).

Keep the existing consumers and order interface. Check the
normalization, generality of the extension and the convention at zero.
Where useful, expose general lemmas that also apply to the remaining
Puiseux order problem described in the review. Put additional helpers
under `QS/Lib/MomentFieldValuation*` and limit edits of existing files
to the place lemma, its immediate comments and the necessary imports.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M218 check.sh`, commit named
files and use `swarm/sw sync M218` for the lane files.

## Setup

Opus xhigh, 14-15, 4 GB, worktree `~/Code/mhd_wt/M218`. Time limit
5 hours from 2026-12-14 10:14 EST.
