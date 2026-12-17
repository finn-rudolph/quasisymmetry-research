# Lean proof lane X305 · the large tilt series classification in 13 and 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X305`.

## Assignment

Prove `QS.LargeTilt.classification : QS.LargeTilt.Classification`
as in §X305 of X293's interface. It is the common formal series step for
[13](../../lean-pressure/statements/TransverseKernelRigidity.md) and
[20](../../lean-pressure/statements/ParticularAlgebraicity.md).
See [X153 H](../X153/horizon.md), [the source computation](../X153/horizon.py),
[its verification](../X153/verify_horizon.py) and [the lifts](../X153/lifts.md).
Check all branches including the constant solution over the stated
coefficient field. Look for an argument that avoids unnecessary expansions.

Use new modules beginning `QS.Lib.LargeTiltSeries` or
`QS.Proofs.LargeTiltSeries`. X293 supplies the arc and the applications.
X304 derives the actual chart equations. Check that the formal argument
uses only the supplied premises and does not assume a dimension bound.

Read the shared interface with
`git show 40ec621:swarm/X293/interfaces.md` and X293’s brief.
ORCH supplies the shared AlgLargeTiltFrame and AlgLargeTiltChart
modules at launch. Check INBOX for updates to those files.
Coordinate any required changes through ORCH.
Preserve all frozen statements and definitions. The written proof
guides the choice of argument. Prefer a shorter mathematical route
if one is available. Verify the affected targets and axiom dependencies.
Report any missing hypothesis promptly. Commit named files and sync.

## Setup

Astra xhigh, 0-1, 5 GB, worktree `~/Code/mhd_wt/X305`. Time limit
5 hours from 2026-12-17 06:02 EST.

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
