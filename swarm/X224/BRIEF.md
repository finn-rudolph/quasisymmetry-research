# Lean proof lane X224 · A shorter contradiction on the fast branch

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X224`. Keep the vacuum project intact.

## Assignment

Implement the strongest sound simplification of statement 20's
fast branch in `QS/Proofs/ParticularAlgSurface.lean` and its
application in `QS/Proofs/ParticularAlgPositive.lean`.

Read X250's lead with `git show 1f0cf57:swarm/X250/NOTES.md` and
the latest X250 notes, results and checks on its branch. Compare the
argument with [X199/result](../X199/result.md), its
[review](../X199/REVIEW.md), X199/fast, X153 F and X223.
Check the hypotheses against the actual caller, including the precise
regularity and constant coefficient of the residual. Verify the proposed
order-four and order-fourteen tests independently and check each use of
the formal series and logarithmic terms. Preserve the frozen statements
and the work establishing access to the branch.

First establish what the shorter argument replaces. Prove the new route
in Lean where sound, using new modules prefixed `QS/Proofs/AlgFastRows`.
If a large certificate is necessary, isolate its exact statement, inputs,
guard conditions, test and consumer for another lane. Keep the current
route available until the replacement checks. Never discard an unmet
obligation without checking every dependent. If a shortcut fails, give
the precise obstacle and prove the parts still useful for `fast_early`
and `fast_pair`. Leave the other targets and generators unchanged.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Follow [pressure proof checks](../../lean-pressure/README.md#proof-checks)
in place of the generic end check. Build affected targets with cached
dependencies, check their axioms and report the results. ORCH runs
the combined package audit. Commit named files and use
`swarm/sw sync X224` for the lane files.

## Setup

Astra xhigh, 0-1, 5 GB, worktree `~/Code/mhd_wt/X224`. Time limit
5 hours from 2026-12-15 14:36 EST.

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
Any extra complexity for speed needs a measured gain that justifies it.
Defer substantial optimization until the complete proof is profiled.
