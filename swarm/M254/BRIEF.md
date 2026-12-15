# Lean proof lane M254 · Force, gauge and radial transport on the definite disk

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M254`. Keep the vacuum project intact.

## Assignment

Prove [18](../../lean-pressure/statements/RadialTransport.md)
in `QS/Proofs/RadialTransport.lean`. Read X175/result and X175/REVIEW,
X162/disk §§1–2, force_free item 3, X164/audit and the cited reviews.
Check all three conclusions under precisely the given input
`IsBoozerDisk`. Preserve the constant-pressure case, the specified
change of gauge, and the compatibility of the homogeneous signals.
If the proof requires several lanes, give the implication from precise
smaller lemmas and close as many as possible. Distinguish the proof
obligations of 18 from the separate chart construction of 17 and the
recurrence in 19.

Use the stated target and new modules with prefix
`QS/Proofs/DiskRadial`. Leave the witness and existing library unchanged.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M254 check.sh`, commit named
files and use `swarm/sw sync M254` for the lane files.

## Setup

Opus xhigh, 2-3, 4 GB, worktree `~/Code/mhd_wt/M254`. Time limit
5 hours from 2026-12-14 18:48 EST.
