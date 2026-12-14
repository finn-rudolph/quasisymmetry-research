# Lean proof lane M212 · Formal mixed arcs and the periodic scalar moment

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M212`. Keep the vacuum project intact.

## Assignment

Continue [M204](../M204/result.md) after [M207](../M207/result.md).
Read both proof reviews, [68049543](../../knowledge/graph/68049543.md),
[X156 §§2–4](../X156/rigidity.md) and X156/REVIEW verdict 5. The target is
[10](../../lean-pressure/statements/PeriodicMomentRigidity.md), specifically
`QS.PeriodicMoment.formal_mixed_arc_S_const` in
`QS/Proofs/TaylorFieldMixedArc.lean`. Follow the
[field plan](../../rounds/R24/formalization/implementation.md#field-library).
Audit any selective ports before using them.

Apply M207's reviewed proposal to the proof of
`QS.PeriodicMoment.mixed_arc_S_const`. Preserve that lemma's exact type.
You may edit the proof files TaylorFieldMixedArc and PeriodicMomentMixedArc
for this purpose. Retire the superseded open lemmas once you have checked
their uses. Work from arbitrary formal data, as the review explains.
Prioritize the algebraic dimension bound in X156 §2 and prove as much
of the remaining argument as possible. Isolate any indispensable
new field theory into precise reusable lemmas. Test the chain through 10,
including the dependency on each outstanding lemma.

Use `MomentField*` as prefix for new modules. Keep the field tools free
of dependence on a specific physical example and the frozen statements
free of any new hypotheses.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M212 check.sh`, commit named
files and use `swarm/sw sync M212` for the lane files.

## Setup

Opus xhigh, 4-7, 4 GB, worktree `~/Code/mhd_wt/M212`. Time limit
5 hours from 2026-12-14 07:33 EST.
