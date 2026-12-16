# Lean proof lane X259 · The projective directions and moving conic in 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X259`.

## Assignment

In [statement 20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `principal_faces` and `Angle.moving` in
[AlgFastBranchPoleTests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean).
Use [X223’s review](../X223/REVIEW.md#eleven-tests-at-a-pole),
[its open lemmas](../X223/result.md#open-lemmas),
[X153’s principal directions](../X153/directions.md) and
[X158 §2](../X158/algebraicity.md#2-principal-directions-and-the-algebraic-norm-case).
Use the frozen dependencies of 20 as stated.

Start with the overlap identified by the reviewer at zero angular
coordinate. Check whether a shared argument on the conic suffices.
Look for a conceptual proof before expanding the projective calculation.
Preserve the hypotheses at the actual place, including the possibility
of a larger residue field. A different proof is welcome.

Use new modules beginning `QS/Proofs/AlgFastConic` or
`QS/Lib/AlgFastConic`. In the shared pole tests file confine edits to
the imports and those two proofs. Leave the other tests, existing generators,
frozen files and witnesses untouched. Small proofs within scope are allowed.
For any large new family of checks give ORCH the exact lemma, guards, inputs,
consumer and first test for a separate certificate writer.

Use targeted cached builds and axiom checks per the pressure guide.
Report any mathematical issue promptly. Commit named files and sync the lane.

## Setup

Astra xhigh, 4-5, 5 GB, worktree `~/Code/mhd_wt/X259`. Time limit
5 hours from 2026-12-16 13:32 EST.

For a short paper and website, keep the argument easy for a fresh agent
to trace through named lemmas. Before expanding a family of cases, look
for a mathematical shortcut. For a large new certificate family outside
your assignment, derive your result from the precise named obligation
and hand off its inputs, guards, source, consumer and first test to ORCH.
Keep small checks with their argument. Any module prefix
restriction above applies to Proofs and Lib. Use lean-pressure/QS/Data/
for bulky generated material where practical, with its generator in gen/
and register rows coordinated with ORCH. Point from the mathematical
lemma to the checked identity and generator. Leave existing files in place.
Use the pressure guide's targeted end checks. No lane-wide audit or
comparator. Use cached dependencies. Work on the conceptual
proof and certificates that naturally fit. Do no memory engineering for
local limits. For larger builds preserve sources and exact commands,
commit your work, request a cluster run and return PAUSED if blocked.
The local cap is for scheduling only. A few hundred GB per job on an
academic cluster is acceptable. Alert ORCH before costly memory work.
Choose the simplest version that passes. Test a large direct identity
on the cluster before splitting a calculation. Optimize only when a
real obstacle to verification appears.
