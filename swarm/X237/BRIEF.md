# Lean proof lane X237 · Compact velocity identities at the isotropic boundary

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X237`. Keep the vacuum project intact.

## Assignment

For statement 27, prove `Horizon.h1_velocities`
in `QS/Lib/IndependentClockDimensionFiniteRing.lean`. See [X213/result](../X213/result.md) and its
[referee report](../X213/REVIEW.md), including the references to the
original proofs and their reviews. Check the fifteen coordinates,
the second derivative of the section parameter and the seven normal
generators. Respect the normalization of w. See X153/horizon and
X165/norm. Account for the apparent negative powers in the velocity
formulas. Keep the fixed section and the cone classification separate.

Use new modules with prefix `QS/Lib/HorizonVelocity`.
Preserve the existing proofs, the other named targets, the witnesses
and all existing generators. If several lanes are needed, derive the
targets from precise smaller lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X237 check.sh`, commit named
files and use `swarm/sw sync X237` for the lane files.

## Setup

Astra xhigh, 2-3, 5 GB, worktree `~/Code/mhd_wt/X237`. Time limit
5 hours from 2026-12-15 10:38 EST.

Use incremental checks only on the workstation. Work on the conceptual
proof and certificates that naturally fit. Do no memory engineering for
local limits. For larger builds preserve sources and exact commands,
commit your work, request a cluster run and return PAUSED if blocked.
Use judgment around 64 GB peak memory on the cluster. If a large peak
looks hard to reduce, alert ORCH before investing hours. Keep code simple.
Any extra complexity for speed needs a measured gain that justifies it.
Defer substantial optimization until the complete proof is profiled.
