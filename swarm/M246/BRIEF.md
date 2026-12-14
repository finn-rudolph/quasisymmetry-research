# Lean proof lane M246 · Construct the normalized Boozer disk in the definite case

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M246`. Keep the vacuum project intact.

## Assignment

Prove [17](../../lean-pressure/statements/DefiniteBoozerDisk.md)
in `QS/Proofs/DefiniteBoozerDisk.lean`. Read [X175](../X175/result.md#17-actual-action-and-full-small-leaves),
the [statement review](../X175/REVIEW.md), X162/geometry §4 and disk §1,
the cited strategy review, and X164/audit §3. Look for reusable local
constructions in existing proofs of 04–07.

Keep both signs and the prescribed action, axis and complete small
leaves. Account explicitly for the change of scale and normalization.
If the full construction requires several lanes, assemble the theorem
from precise smaller steps and close as many as possible in this lane.
Use the target and new modules with prefix `QS/Proofs/DefiniteDisk`.
Leave the witness to a separate lane.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M246 check.sh`, commit named
files and use `swarm/sw sync M246` for the lane files.

## Setup

Opus xhigh, 2-3, 4 GB, worktree `~/Code/mhd_wt/M246`. Time limit
5 hours from 2026-12-14 16:51 EST.
