# Lean proof lane M240 · Azimuthal fields on a resonant band

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M240`. Keep the vacuum project intact.

## Assignment

Prove [32](../../lean-pressure/statements/ResonantAzimuthal.md)
`QS.ResonantAzimuthal.proof` in `QS/Proofs/ResonantAzimuthal.lean`.
See the source links there, including the review of the moment argument,
X164/audit §1, X182/result and its review. Use the action and defect
identities already available in the project.

Work on the full regular band, with no axis assumed. Keep the same fixed
line throughout the interval and the sign and unit-speed conventions of
32. Check the nonzero constant, field direction, current and pressure
conclusions separately. Use new modules prefixed `ResonantBand`.
Leave the witness and the proofs that consume this result alone.
Do not use 35, 40, 41 or the global dimensional conclusion as an input.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M240 check.sh`, commit named
files and use `swarm/sw sync M240` for the lane files.

## Setup

Opus xhigh, 4-7, 4 GB, worktree `~/Code/mhd_wt/M240`. Time limit
5 hours from 2026-12-14 15:58 EST.
