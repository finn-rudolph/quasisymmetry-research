# Lean proof lane X200 · Places of moving algebraic pressure data

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X200`. Keep the vacuum project intact.

## Assignment

Prove [21](../../lean-pressure/statements/ParticularPlaces.md)
in `QS/Proofs/ParticularPlaces.lean`. Read X178/result and review,
the X151 proof map and review cited in the companion, and the X87
calculations. Start from the precise algebraic assumption of 21.
Keep any general valuation and local series tools reusable. Follow
the pressure package provenance rule for any selective port.
Keep independence from 20 and the vacuum theorem.

Use new modules prefixed `QS/Proofs/ParticularPlace` or
`QS/Lib/ParticularPlace`. If several lanes are needed, prove the
implication from precise smaller lemmas and close as many as possible.
Leave the witness and other companion proofs untouched.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X200 check.sh`, commit named
files and use `swarm/sw sync X200` for the lane files.

## Setup

Astra xhigh, 14-15, 4 GB, worktree `~/Code/mhd_wt/X200`. Time limit
5 hours from 2026-12-14 21:42 EST.
