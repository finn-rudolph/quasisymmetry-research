# Lean proof lane X303 · the independent exponential example for 27

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X303`.

## Assignment

Prove the second existential in [27’s witness](../../lean-pressure/QS/Statements/IndependentClockDimension_witness.lean).
Read [the English account](../../lean-pressure/statements/IndependentClockDimension.md#witnesses)
and [X180’s checks](../X180/REVIEW.md#witnesses).
Prove both transcendence assertions for the stated Taylor fields
and check the exact signed clocks and all six pair laws. Look for
an elementary argument using the existing differential field and
clock lemmas. This example only requires Riccati among the row equations.

Use new modules beginning `QS.Lib.IndependentExample` or
`QS.Proofs.IndependentExample`. If [X297’s first existential](../X297/BRIEF.md)
is available, also assemble the proof in
`QS.Proofs.IndependentClockDimension_witness`. Otherwise give a
named lemma for the second half and coordinate with ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Carry AGENTS.md forward in handoffs. ORCH resumes from
swarm/ORCH/WORKING_MEM.md, the repository rules and both full Lean guides.

Astra xhigh, 4-5, 5 GB, worktree `~/Code/mhd_wt/X303`. Time limit
5 hours from 2026-12-17 07:15 EST.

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
