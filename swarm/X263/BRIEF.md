# Lean proof lane X263 · Mixed calculations in statement 14

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` for conventions and
`lean-pressure/README.md`. Only the pressure project is in scope. Work in a
private worktree. The user wants files organized by mathematical content.

## Assignment

Check the large calculations for [14](../../lean-pressure/statements/BinormalMixedRigidity.md)
and their uses in 15. Follow the [calculation index](../../lean-pressure/CALCULATIONS.md),
[X252](../X252/result.md), [M245](../M245/result.md),
[X190](../X190/result.md) and [X201](../X201/result.md).
Inspect the 55 mixed or generated Proofs files as well as M245’s nine
RankRows helpers in Lib. Check the actual generators and imports. The
file count is an inventory, never a target.

Prefer a common proof, or evaluation from the original expressions, to
intermediate tables. Consolidate any divisions made solely for size.
Keep independent mathematical identities distinct if that makes them
easier to use. Move remaining bulky generated inputs and closed checks
into `lean-pressure/QS/Data/`. Leave short uses and applications with
the proofs. Preserve every frozen file, guard and mathematical target.
Small proofs for the change are allowed. Keep generator entry points in
`lean-pressure/gen/`, test regeneration, and send replacement register
rows, hashes and removed paths to ORCH in `swarm/X263/REGISTER.md`.
Edit only section 14 in the index. Leave historical reports intact.

Check the replacement against the original inputs, including derivative
orders, normalizations and exceptions. Verify the affected modules and
tests and the dependencies of 14 and 15 with the targeted workflow.
Report any remaining large family and why it is needed.

## Setup

Astra xhigh, 8-11, 5 GB, worktree `~/Code/mhd_wt/X263`. Time limit
5 hours from 2026-12-16 16:00 EST.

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
