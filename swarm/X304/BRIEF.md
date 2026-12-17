# Lean proof lane X304 · the two large tilt charts in 13 and 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X304`.

## Assignment

Prove both `largeTiltReady` theorems from §X304 of X293's interface
including the final 05:45 correction to `AlgLargeTiltZero`. Keep the
vanishing factors explicit. Supply `Prepared` in both conclusions. This
includes the additional `ZeroLaws` for the vanishing profile. Verify the
normalizations for [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
and [20](../../lean-pressure/statements/ParticularAlgebraicity.md).
See [X153 H](../X153/horizon.md), [its calculation](../X153/horizon.py),
[X157](../X157/algebraic.md), [X158](../X158/algebraicity.md) and
[X226’s review](../X226/REVIEW.md). Check the substitutions in the actual
charts and all required nonvanishing assumptions. Share the argument
between the two settings where possible.

Use new modules beginning `QS.Lib.LargeTiltRows`,
`QS.Proofs.AlgLargeTiltRows` or `QS.Proofs.TransverseLargeTiltRows`.
X293 supplies the rest of the reduction and both applications. X305 handles
the power series classification.

Read the shared interface with
`git show 9c7b21c:swarm/X293/interfaces.md` and X293’s brief.
ORCH supplies the shared AlgLargeTiltFrame and AlgLargeTiltChart
modules and AlgLargeTiltZero at launch. Check INBOX for updates to those files.
Coordinate any required changes through ORCH.
Preserve all frozen statements and definitions. The written proof
guides the choice of argument. Prefer a shorter mathematical route
if one is available. Verify the affected targets and axiom dependencies.
Report any missing hypothesis promptly. Commit named files and sync.

## Setup

Astra xhigh, 2-3, 5 GB, worktree `~/Code/mhd_wt/X304`. Time limit
5 hours from 2026-12-17 05:53 EST.

The local hold is lifted. Share one slot for small incremental local Lean
checks. Use LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock
before each targeted swarm/sw lean-pressure command. The cluster remains
available for larger checks. Keep total local memory within the shared 10 GB cap.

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
Local agents and ORCH builds together have a 10 GB ceiling. This scheduling
limit is enforced in one shared systemd slice. No workstation memory tuning. A few hundred GB per job on an
academic cluster is acceptable. Alert ORCH before costly memory work.
Choose the simplest version that passes. Test a large direct identity
on the cluster before splitting a calculation. Optimize only when a
real obstacle to verification appears.
