# Lean proof lane M215 · Infinite order defect estimates near singular orbits

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M215`. Keep the vacuum project intact.

## Assignment

Prove [07](../../lean-pressure/statements/SingularDefectBounds.md),
`QS.SingularDefectBounds.proof` in `QS/Proofs/SingularDefectBounds.lean`.
Use [a2d18233](../../knowledge/graph/a2d18233.md),
X162/geometry §2 on relative flatness, X162/REVIEW,
X165/fields and X164/audit §2. Read X174/result and its REVIEW,
and M194's work on 03.

Use the frozen 03 with the given action data. Preserve the quantifiers
on spatial derivatives and on critical orbits, including the case of
zero speed on an open set. Check the downstream uses on the two
singular branches. Work on the main theorem and prefix the helpers
with `SingularDefect`. Leave the witness to M214.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M215 check.sh`, commit named
files and use `swarm/sw sync M215` for the lane files.

## Setup

Opus xhigh, 4-7, 4 GB, worktree `~/Code/mhd_wt/M215`. Time limit
5 hours from 2026-12-14 09:48 EST.
