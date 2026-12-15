# Lean proof lane X188 · Local Boozer chart for a definite Hessian

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X188`. Keep the vacuum project intact.

## Assignment

Prove `QS.DefiniteDisk.exists_local_disk` in
`QS/Proofs/DefiniteDiskConstruction.lean`. This is the remaining input
of [17](../../lean-pressure/statements/DefiniteBoozerDisk.md). See
[M246's description](../M246/result.md), [the review](../M246/REVIEW.md),
X175/result and review, X162/geometry §4 and X164/audit §3.
Look for reusable results in 04–07. Use the original units, the prescribed
action, and both forms through the axis. M246 handles the later rescaling.

Use new helper modules prefixed `QS/Proofs/DefiniteChart`. Leave the
witness untouched. If several lanes are needed, prove the implication
from precise smaller lemmas and close as many as possible. Document the
construction that each further lane needs to supply.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X188 check.sh`, commit named
files and use `swarm/sw sync X188` for the lane files.

## Setup

Astra xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/X188`. Time limit
5 hours from 2026-12-14 19:55 EST.
