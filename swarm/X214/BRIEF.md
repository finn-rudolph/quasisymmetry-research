# Lean proof lane X214 · Four rows with an independent clock

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X214`. Keep the vacuum project intact.

## Assignment

Prove [28](../../lean-pressure/statements/IndependentClockExclusion.md)
in `QS/Proofs/IndependentClockExclusion.lean`. Read X180/result
and review, X161 and the X165 extension cited in the companion.
Use 27's frozen interface as appropriate. Preserve the exact Taylor
hypotheses, both dimensions and both pairs. Separate the mathematical
reductions from any finite calculations. If further certificates are
needed, specify the mathematical identities before the computation.

Use new modules starting with `QS/Proofs/IndependentClockExclusion` or
`QS/Lib/IndependentClockExclusion`. Keep other companion proofs, existing
generators and witnesses unchanged. Where several lanes are needed,
derive the target from precise smaller lemmas and prove as many as
possible. Identify the sources and dependencies of each open step.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X214 check.sh`, commit named
files and use `swarm/sw sync X214` for the lane files.

## Setup

Astra xhigh, 4-5, 5 GB, worktree `~/Code/mhd_wt/X214`. Time limit
5 hours from 2026-12-15 10:22 EST.

Use incremental checks only on the workstation. Work on the conceptual
proof and certificates that naturally fit. Do no memory engineering for
local limits. For larger builds preserve sources and exact commands,
commit your work, request a cluster run and return PAUSED if blocked.
Use judgment around 64 GB peak memory on the cluster. If a large peak
looks hard to reduce, alert ORCH before investing hours. Keep code simple.
Any extra complexity for speed needs a measured gain that justifies it.
Defer substantial optimization until the complete proof is profiled.
