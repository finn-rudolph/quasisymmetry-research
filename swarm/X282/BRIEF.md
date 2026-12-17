# Lean proof lane X282 · The two leading comparisons for 25

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X282`.

## Assignment

For [25](../../lean-pressure/statements/ClockCurveExclusion.md)
prove `Rates.third_projection_raw` and
`Rates.Stationary.negative_half_raw` in
[StationaryEnd](../../lean-pressure/QS/Lib/ClockEndBalanceStationaryEnd.lean).
Read the [A and B handoff](../X241/certificates.md#a-and-b--leading-third-and-first-matches),
[its referee’s qualification](../X241/REVIEW_1.md), [X152](../X152/poles.md)
and [X266’s related comparisons](../X266/result.md).
Use the two complete degree-four rows. Test the positive quarter-speed
coefficient first. Cover the bounded and divergent cases of A and the
first cosine at negative half speed in B. In particular, account for the
first pair when its residue vanishes at signed speed −3/4. The review
explains why a naive coefficient truncation can lose terms.

Use new modules beginning `QS.Lib.ClockLeadingMatch` or
`QS.Proofs.ClockLeadingMatch`. Edit only the two assigned lemmas
and imports in StationaryEnd. Verify the actual series applications
including all conditions for the finite identities.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 2-3, 5 GB, worktree `~/Code/mhd_wt/X282`. Time limit
5 hours from 2026-12-16 20:46 EST.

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
