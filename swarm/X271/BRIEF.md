# Lean proof lane X271 · The two product tests at the star for 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X271`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md) prove
`Path.mixed_products` and `Path.axis_products` in
[StarTests](../../lean-pressure/QS/Proofs/AlgFastBranchStarTests.lean).
Use [X265’s recurrence](../X265/result.md#input-for-the-star-and-secondary-recurrences),
[X223’s review](../X223/REVIEW.md), [X158 §3](../X158/algebraicity.md#3-the-last-surface)
and [its mixed calculation](../X158/check_mixed.py). Keep the resonant
coefficient free. Check the actual germs, index conventions and all guards.
Read X272’s handoff for both branches with
`git show acd6a7a:swarm/X272/NOTES.md`. Use a common series lemma
for 13 and 20 wherever feasible, covering the mixed products and
tilt and norm axes. X272 owns the specialization to the actual germs
of 13. You own the common argument and all the applications to 20.
Preserve both resonances. Coordinate with X272 through ORCH early,
especially if you find the common hypotheses need adjustment.
Report what can be used at the two secondary points. If a substantial new certificate family
is needed, give ORCH the exact inputs and the precise missing identity
early and keep working on its application.

Edit only the two assigned proofs and imports in the shared file.
New helpers should start with `QS.Lib.AlgStar` or `QS.Proofs.AlgStar`.
Leave `TiltCurve.quadratic` to the isotropic direction work.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 2-3, 5 GB, worktree `~/Code/mhd_wt/X271`. Time limit
5 hours from 2026-12-16 18:50 EST.

For a short paper and website, keep the argument easy for a fresh agent
to trace through named lemmas. Before expanding a family of cases, look
for a mathematical shortcut. For a large new certificate family outside
your assignment, derive your result from the precise named obligation
and hand off its inputs, guards, source, consumer and first test to ORCH.
Apply this to inherited algebra too. First decide whether any large
generated files are actually needed. Prefer direct checks from the inputs.
Remove intermediates and splits kept only for old workstation memory
limits. Explain why any large family still needs to be generated.
There is no file size limit. Do not split files for size.
Keep small checks with their argument. Any module prefix
restriction above applies to Proofs and Lib. Use lean-pressure/QS/Data/
for all bulky generated tables and checks, with generators in gen/
and register rows coordinated with ORCH. Point from the mathematical
lemma to the checked identity and generator. Preserve verified inputs until the replacement passes.
Place a reason immediately before each set_option maxHeartbeats.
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
