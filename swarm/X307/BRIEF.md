# Lean proof lane X307 · exceptional directions in 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X307`.

## Assignment

Prove `QS.RankTransverse.V.Path.no_other` in
[TransverseInvPath](../../lean-pressure/QS/Proofs/TransverseInvPath.lean)
for [companion 13](../../lean-pressure/statements/TransverseKernelRigidity.md).
Use the alternatives of `Fast.Chart.exceptional` in
[TransverseAlgProjective](../../lean-pressure/QS/Proofs/TransverseAlgProjective.lean).
The sources are [X157](../X157/algebraic.md), [X153](../X153/directions.md)
and [X226’s review](../X226/REVIEW.md).

Use the existing arguments. Read X295 for the conic, X278, X285 and X294
for the vertical cases, X293 for pure tilt and X284 for the isolated
direction. X292 supplies the common isotropic rigidity input. See their
result files and application tests. ORCH supplies any pending modules in
your worktree. Check that the argument is independent of the later
dimension bound and that none of its inputs depends on `Path.no_other`.

First connect the five inputs of X293 in `AlgLargeTiltInputs`,
`AlgLargeTiltTest` and `TransverseLargeTiltEnd` using the proofs from
X292 and X304–X306. Check both `Path.pure_x` and `LargeTilt.exclude` in 20.
Keep the changes to these applications, `Path.no_other` and imports, with
a small helper module in `QS.Proofs.TransverseOther` if useful. Keep X292's and X272's edits to the
adjacent proofs. Preserve frozen statements and definitions. The written
route is guidance. Take a shorter mathematical route when available.
Test the affected modules and inspect the axiom reports for
`Path.no_other` and `Path.principal_direction`. Report inherited
obligations separately from anything new. No new data is expected.

## Setup

Carry AGENTS.md forward in handoffs. ORCH resumes from
swarm/ORCH/WORKING_MEM.md, the repository rules and both full Lean guides.

Astra xhigh, 0-1, 5 GB, worktree `~/Code/mhd_wt/X307`. Time limit
5 hours from 2026-12-17 08:33 EST.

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
