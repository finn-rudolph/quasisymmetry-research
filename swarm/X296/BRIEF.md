# Lean proof lane X296 · the quadratic example for 25, 28 and 29

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X296`.

## Assignment

Prove [25’s witness](../../lean-pressure/QS/Statements/ClockCurveExclusion_witness.lean),
[29’s witness](../../lean-pressure/QS/Statements/PressureP6Rigidity_witness.lean)
and the second existential of [28’s witness](../../lean-pressure/QS/Statements/IndependentClockExclusion_witness.lean)
as a reusable lemma. Read the English companions, [X164’s conic](../X164/controls.md),
[its review](../X164/REVIEW.md), the witness sections in the
[X179](../X179/REVIEW.md#witnesses), [X180](../X180/REVIEW.md#witnesses)
and [X181](../X181/REVIEW.md#witnesses) reviews, and
[X264](../X264/result.md#argument-and-reuse). Use X264’s helix for 29(a).
Use one moving example where possible. Keep the two clock fields
distinct. Check the turn, compatibility, the positive amplitude
and all-center clauses. Use existence of a suitable root if sufficient.

Use new modules beginning `QS.Lib.ClockQuadraticExample` or
`QS.Proofs.ClockQuadraticExample`. Edit the assigned proof stubs for
25 and 29 only. Hand off the lemma for 28 to ORCH. Check for reuse of
the existing conic definitions and pressure checks, noting X254’s
updated pre-P5 application. Coordinate any general conic work with ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 0-1, 5 GB, worktree `~/Code/mhd_wt/X296`. Time limit
5 hours from 2026-12-17 06:33 EST.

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
