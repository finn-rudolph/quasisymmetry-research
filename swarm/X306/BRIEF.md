# Lean proof lane X306 · large tilt at the second equilibrium in 13 and 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X306`.

## Assignment

Prove `QS.LargeTilt.edgeClassification : QS.LargeTilt.EdgeClassification`
for the second equilibrium, the common input to the large tilt exclusions in
[13](../../lean-pressure/statements/TransverseKernelRigidity.md)
and [20](../../lean-pressure/statements/ParticularAlgebraicity.md).

Read the endpoint section of `git show e4e1ba6:swarm/X293/interfaces.md`
and X293’s brief. Read the experiments in the same revision of X293's
edge.py, edge_tail.py and edge_guards.py. Use the final guard
reductions in the interface as leads. The precise target is in
`QS.Proofs.AlgLargeTiltInputs`. Keep your proof in a separate module. See also [X153 L](../X153/lifts.md) and
[the original equations](../X153/horizon.md).
Check the two exceptional profiles and the regular recurrence, including
the constant solution. Preserve all coefficient field and sign choices.
If a hypothesis needs to change, report the issue and the reason promptly.
Look for a simpler mathematical argument before developing a certificate.

ORCH supplies AlgLargeTiltFrame and AlgLargeTiltEdge at launch.
Coordinate any required changes through ORCH.
Use new modules beginning `QS.Lib.LargeTiltEndpoint` or
`QS.Proofs.LargeTiltEndpoint`. X305 handles the separate expansion
at the origin. X293 handles applications. Preserve the frozen files.
Verify the targets and axiom dependencies. Commit named files and sync.

## Setup

Astra xhigh, 4-5, 5 GB, worktree `~/Code/mhd_wt/X306`. Time limit
5 hours from 2026-12-17 06:25 EST.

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
