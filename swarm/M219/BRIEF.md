# Lean proof lane M219 · The algebraic coefficient equations for the mixed arc

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M219`. Keep the vacuum project intact.

## Assignment

Continue the proof of [10](../../lean-pressure/statements/PeriodicMomentRigidity.md)
with the three one-variable coefficient claims in
[M212, item 4](../M212/result.md#L47) needed for
`IsMixedArcState.false_of_place_mw`. Read [X156 §3](../X156/rigidity.md#L172),
[M212's review](../M212/REVIEW.md#L131) including its qualifications
on the coefficients, and the existing `QS.MomentField` library. See
[M218](../M218/result.md) for order extension and finite places.

Use the hypotheses and constants available in this application, with
all exceptional cases identified explicitly. The referee suggests a
shortcut. Verify it independently if using it. Record exactly how the
results apply to the equations in §3. Use new modules under
`QS/Lib/MomentFieldCoefficient*` and new tests as needed. Keep
`MomentFieldPlace` and the remaining mixed-arc assembly for the other
lanes. Do not introduce any open lemma for a calculation beyond this
assignment.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M219 check.sh`, commit named
files and use `swarm/sw sync M219` for the lane files.

## Setup

Opus xhigh, 4-7, 4 GB, worktree `~/Code/mhd_wt/M219`. Time limit
5 hours from 2026-12-14 11:20 EST.
