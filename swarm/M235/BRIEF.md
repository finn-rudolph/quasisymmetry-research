# Lean proof lane M235 · Propagating rotation through the regular interval

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M235`. Keep the vacuum project intact.

## Assignment

Prove [35](../../lean-pressure/statements/PropagateRotation.md)
`QS.PropagateRotation.proof` in `QS/Proofs/PropagateRotation.lean`,
using 33 and 34 exactly as frozen. See [the review](../X183/REVIEW.md#35--propagaterotation),
X155/continuation §5, X162/geometry §5, X164/audit and the sources in
35, and the existing tests in `QS/Tests/PropagationInterfaces.lean`.

Prove the implication with both join inputs explicit, then apply it
to the two pending proof terms. Cover either side at the end of an
interval, all ambient derivatives of the difference, the same fixed axis,
and preservation of the given leaves and field under every finite rotation.
Look for reusable lemmas for the application in 41. Use new helper
modules prefixed `Propagate`. Leave the proofs of 33 and 34 to separate
lanes. Do not generalize the frozen problem to X186.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M235 check.sh`, commit named
files and use `swarm/sw sync M235` for the lane files.

## Setup

Opus xhigh, 12-13, 4 GB, worktree `~/Code/mhd_wt/M235`. Time limit
5 hours from 2026-12-14 14:24 EST.
