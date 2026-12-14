# Lean proof lane M249 · Continuation across a regular torus with nonzero pairing

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M249`. Keep the vacuum project intact.

## Assignment

Prove [33](../../lean-pressure/statements/NonzeroPairingJoin.md) in
`QS/Proofs/NonzeroPairingJoin.lean`. Read X182/result, the X182 review, the
sources in the companion and X183 on the use of 33 in 35. Use the
proved 03 and 31 where appropriate. If further lanes are needed, give
the full implication from precise smaller lemmas and prove as much
as possible with them. Keep the speed-zero case and both directions.
Do not use 35 or 40, which depend on this statement.

Use the target and new modules prefixed `QS/Proofs/NonzeroJoin`.
Keep any geometric or transport lemmas that do not require variation
of strength separate where natural. This will help a later formalization
of X186. No change of scope or new public statement is requested.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M249 check.sh`, commit named
files and use `swarm/sw sync M249` for the lane files.

## Setup

Opus xhigh, 6-7, 4 GB, worktree `~/Code/mhd_wt/M249`. Time limit
5 hours from 2026-12-14 17:48 EST.
