# Lean proof lane X241 · Logarithmic balances at a curvature pole

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X241`. Keep the vacuum project intact.

## Assignment

For statement 25, prove `EndPlace.bounded_parameters`, `EndPlace.divergent_rates` and `EndPlace.three_fifths`
in `QS/Proofs/ClockCurveExclusionLocal.lean`. See [X211/result](../X211/result.md) and its
[referee report](../X211/REVIEW.md), including the references to the
original proofs and their reviews. Use X211's first three
review items. Inspect the suggested fractional lift at 6/5 against
the actual row coefficients. Keep the ordinary place proofs separate.
Expose common estimates that later calculations can use.

Use new modules with prefix `QS/Lib/ClockEndBalance`.
Preserve the existing proofs, the other named targets, the witnesses
and all existing generators. If several lanes are needed, derive the
targets from precise smaller lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X241 check.sh`, commit named
files and use `swarm/sw sync X241` for the lane files.

## Setup

Astra xhigh, 14-15, 5 GB, worktree `~/Code/mhd_wt/X241`. Time limit
5 hours from 2026-12-15 10:56 EST.

Use incremental checks only on the workstation. Work on the conceptual
proof and certificates that naturally fit. Do no memory engineering for
local limits. For larger builds preserve sources and exact commands,
commit your work, request a cluster run and return PAUSED if blocked.
Use judgment around 64 GB peak memory on the cluster. If a large peak
looks hard to reduce, alert ORCH before investing hours. Keep code simple.
Any extra complexity for speed needs a measured gain that justifies it.
Defer substantial optimization until the complete proof is profiled.
