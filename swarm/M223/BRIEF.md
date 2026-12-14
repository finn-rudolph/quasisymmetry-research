# Lean proof lane M223 · Shear flows illustrating magnetic time analyticity

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M223`. Keep the vacuum project intact.

## Assignment

Prove the entire [31 witness](../../lean-pressure/statements/MagneticTimeAnalytic.md#witnesses)
in `QS/Proofs/MagneticTimeAnalytic_witness.lean`. See
[the frozen witness](../../lean-pressure/QS/Statements/MagneticTimeAnalytic_witness.lean)
and [M210's proof of the main theorem](../M210/result.md).
Keep the arbitrary smooth profiles, both pressure examples and first
spatial variation. Use `QS/Lib/MagneticShear*` for any new helper modules.
Leave the main theorem and all previous proofs untouched.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M223 check.sh`, commit named
files and use `swarm/sw sync M223` for the lane files.

## Setup

Opus xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/M223`. Time limit
5 hours from 2026-12-14 13:28 EST.
