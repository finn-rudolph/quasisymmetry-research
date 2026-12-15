# Lean proof lane X198 · The physical and algebraic pressure rows

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X198`. Keep the vacuum project intact.

## Assignment

Prove [19](../../lean-pressure/statements/PressureRows.md)
in `QS/Proofs/PressureRows.lean`. Read X175/result and review,
especially the distinction between physical inputs and independent
algebra, X162/disk, X164 and the sources in the companion. Inspect
the already proved pressure identities in the library. Coordinate
through the frozen statement of 18. Its proof is assigned separately.

Keep the full quantifiers on the increments and the physical reconstruction.
If multiple lanes are needed, prove the implication from precise smaller
lemmas and close as many as possible. Separate reusable coefficient
lemmas. Use new modules prefixed `QS/Proofs/DiskRows`. Leave the witness,
18, and the consumers of 19 to other lanes.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X198 check.sh`, commit named
files and use `swarm/sw sync X198` for the lane files.

## Setup

Astra xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/X198`. Time limit
5 hours from 2026-12-14 21:11 EST.
