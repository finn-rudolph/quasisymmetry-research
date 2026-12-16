# Lean proof lane X219 · Two signed limits at zero curvature

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X219`. Keep the vacuum project intact.

## Assignment

For statement 21, prove `zero_slow` and `zero_one_sided`
in `QS/Proofs/ParticularPlaceZero.lean`. See [X200/result](../X200/result.md) and its
[referee report](../X200/REVIEW.md), including the references to the
original proofs and their reviews. Use X151 D §§2–3. Treat the
exceptional coefficient and allow one signed variable still to have
a smaller pole. Keep any reusable formal series tools separate.

Use new modules with prefix `QS/Proofs/PlaceZeroSigned`.
Preserve the existing proofs, the other named targets, the witnesses
and all existing generators. If several lanes are needed, derive the
targets from precise smaller lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X219 check.sh`, commit named
files and use `swarm/sw sync X219` for the lane files.

## Setup

Astra xhigh, 6-7, 5 GB, worktree `~/Code/mhd_wt/X219`. Time limit
5 hours from 2026-12-15 11:14 EST.

Use incremental checks only on the workstation. Work on the conceptual
proof and certificates that naturally fit. Do no memory engineering for
local limits. For larger builds preserve sources and exact commands,
commit your work, request a cluster run and return PAUSED if blocked.
Use judgment around 64 GB peak memory on the cluster. If a large peak
looks hard to reduce, alert ORCH before investing hours. Keep code simple.
Any extra complexity for speed needs a measured gain that justifies it.
Defer substantial optimization until the complete proof is profiled.
