# Lean proof lane X274 · Sylvester determinants and specialization for 25

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X274`.

## Assignment

For [25](../../lean-pressure/statements/ClockCurveExclusion.md), carry out
item 3 of [X242’s review](../X242/REVIEW.md#recommended-division-of-work).
See [X258’s handoff](../X258/projection.md), [its review](../X258/REVIEW.md)
and [the projection script](../X242/review/projection.py).
ORCH will merge X273 at `cb35808` into your worktree before launch.
Use `Kind.Projection` in ClockProfileApplication as the exact target.
Before coding, read X273’s proposed interface via
`git show 9471d21:swarm/X273/NOTES.md`. This includes the coefficient
ring, maps, degree conventions and shared column signature. Send your
precise statement and finite field requirements back via ORCH promptly.
See also `git show 3862996:swarm/X273/interface.md` for the
precise inputs and modular tests. The updated note permits monic b
and gives the scaling. X273 proved
`moveColumn` at `58c68e2` in `QS.Lib.ClockProfileColumn`.
Start with reusable Lean proofs that make the degree bound, scaling,
reduction and coprimality argument precise. Preserve the exceptional
values and avoid using the observed second degree as a characteristic
zero hypothesis. Use a ring supporting the required maps. Agree the exact
interface with X273 through ORCH early. X273 owns the preceding recurrence,
three minors, shared column operation and final application.
Certify the finite field tests if inputs and time permit. Otherwise
specify precisely the remaining tests, inputs, first verification and
consumer for the certificate writer. Seek a simpler mathematical
argument where available. Do not start an independent optimization study.

Use new modules beginning with `QS.Lib.ClockSylvester` or
`QS.Proofs.ClockSylvester`. Coordinate shared code through ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 0-1, 5 GB, worktree `~/Code/mhd_wt/X274`. Time limit
5 hours from 2026-12-16 18:11 EST.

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
