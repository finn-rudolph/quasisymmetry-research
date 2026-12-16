# Lean proof lane X258 · Shared mixed pole equations in 25

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X258`.

## Assignment

In [statement 25](../../lean-pressure/statements/ClockCurveExclusion.md)
take the first item of [X242’s referee proposal](../X242/REVIEW.md#recommended-division-of-work).
Derive the shared equations for the four admissions in
`QS/Lib/ClockMixedPoleProjection.lean`. Connect the existing four applications
to the common result. Work from the actual packed rows, keeping the guards,
both profiles and all phases. Check that the argument covers a vanishing
first oscillator. Preserve the existing signatures.

Use the [review’s reconstruction](../X242/REVIEW.md#from-the-actual-rows-to-the-eight-equations),
[new projection](../X242/REVIEW.md#one-projection-per-profile),
[X242’s coefficient dictionary](../X242/shortcut.md) and the original
sources and reviews linked in [X242’s report](../X242/result.md).
The referee suggests a first test. Check that it connects to the required
conclusion before extending it. If a simpler derivation works, use it.

Give the next writer a precise interface for the remaining determinant
argument, including the polynomial variables, field, exceptional values,
the data needed for verification and which theorem uses it. Leave the
large determinants and specialization to their own assignments. Flag any
discrepancy with the mathematical evidence promptly.

Use new modules beginning `QS/Lib/ClockMixedJet` or
`QS/Proofs/ClockMixedJet` and edit the projection module as needed.
Small proofs in scope are allowed. Preserve the frozen files, other
assignments, witnesses and existing generators. Follow the pressure
workflow for targeted builds and axiom checks. Commit named files and
sync the lane.

## Setup

Astra xhigh, 0-1, 5 GB, worktree `~/Code/mhd_wt/X258`. Time limit
5 hours from 2026-12-16 13:29 EST.

For a short paper and website, keep the argument easy for a fresh agent
to trace through named lemmas. Before expanding a family of cases, look
for a mathematical shortcut. For a large new certificate family outside
your assignment, derive your result from the precise named obligation
and hand off its inputs, guards, source, consumer and first test to ORCH.
Keep small checks with their argument. Any module prefix
restriction above applies to Proofs and Lib. Use lean-pressure/QS/Data/
for bulky generated material where practical, with its generator in gen/
and register rows coordinated with ORCH. Point from the mathematical
lemma to the checked identity and generator. Leave existing files in place.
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
