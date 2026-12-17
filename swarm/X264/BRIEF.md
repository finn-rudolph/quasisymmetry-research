# Lean proof lane X264 · The helical and moving quartic witnesses

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X264`.

## Assignment

Prove `QS.QuarticRigidity_witness` in the matching proof file for
[23](../../lean-pressure/statements/QuarticRigidity.md).
Use [X178’s review and controls](../X178/REVIEW.md#witnesses), the
frozen pressure rows, X87 and the sources of the English statement.
This is witness work only. X254 is reorganizing the proof of 23.

The helix occurs in [26](../../lean-pressure/statements/CubicFirstExclusion.md)
and [29](../../lean-pressure/statements/PressureP6Rigidity.md) as well.
Export a single reusable version that satisfies all three sets of requirements,
including compatibility, if possible. Check its projections to the two
other first clauses. For the moving example look for reusable conic data
for [22](../../lean-pressure/statements/ParticularConics.md). Tell ORCH
which lemmas other writers should use. Leave the other witness proof files
to their writers. Use helper modules beginning `QS.Proofs.QuarticExample`
or `QS.Lib.QuarticExample`. Avoid any dependence on the large certificates
for the obstruction.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/X264`. Time limit
5 hours from 2026-12-16 15:05 EST.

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
