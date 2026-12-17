# Lean proof lane X300 · the half-speed example for 21 and 22

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X300`.

## Assignment

Prove [22’s witness](../../lean-pressure/QS/Statements/ParticularConics_witness.lean)
and the first existential in [21’s witness](../../lean-pressure/QS/Statements/ParticularPlaces_witness.lean)
using a single half-speed example. Read both English companions,
[X178’s checks](../X178/REVIEW.md#witnesses), [X31](../X31/fourth_complete_theorem.md),
[X151 §5](../X151/REVIEW.md#L47) and [X87’s places](../X87/exporter.md#algebraic-controls-at-individual-places).
Use [X264’s handoff](../X264/result.md#argument-and-reuse) for 22(a)
and the conic machinery at both speeds. Check the actual P5 hypotheses
without assuming them in deriving the rows. For 21(a) check all four
places in the same germ field, including the two different limits.
If the construction and the places need separate work, prioritize
the common analytic example with all premises through lower algebraicity
and flag the exact interface to ORCH.

Use new modules beginning `QS.Lib.HalfSpeedExample` or
`QS.Proofs.HalfSpeedExample` and the witness proof stub for 22.
Give the first half of 21 as a named lemma. Coordinate assembly with
the second half through ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 2-3, 5 GB, worktree `~/Code/mhd_wt/X300`. Time limit
5 hours from 2026-12-17 06:55 EST.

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
