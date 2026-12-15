# Lean proof lane X208 · The two necessary moving geometries at P5

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X208`. Keep the vacuum project intact.

## Assignment

Prove [22](../../lean-pressure/statements/ParticularConics.md)
in `QS/Proofs/ParticularConics.lean`. Read X178/result and review,
especially the scope of 21, and X151/level5 and its review.
Use the frozen statements of 20 and 21 as needed. Establish the
same constants throughout the whole interval, including across
turning points. Keep track of which quantities are signed.

Use new modules prefixed `QS/Proofs/ParticularConic` or
`QS/Lib/ParticularConic`. Do not edit the work on 20 or 21, the
witnesses or the existing generators. If several lanes are needed,
prove the implication from precise smaller lemmas and close as many
as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X208 check.sh`, commit named
files and use `swarm/sw sync X208` for the lane files.

## Setup

Astra xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/X208`. Time limit
5 hours from 2026-12-14 22:11 EST.
