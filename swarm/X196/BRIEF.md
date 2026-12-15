# Lean proof lane X196 · Rotation near a core with zero Hessian

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X196`. Keep the vacuum project intact.

## Assignment

Prove [39](../../lean-pressure/statements/ZeroHessianRotation.md)
in `QS/Proofs/ZeroHessianRotation.lean`. See X185/result and review,
X168/orbit, amplitude and rotation, the review and audit of variants,
and the X154 and X164 sources in the companion. Use [M247's variation
identities](../M247/result.md). Choose the cleanest route for smooth
data. Check the use of fitted rotations, constant pressure and every
allowed primitive. Keep independence from 40.

Use new modules prefixed `QS/Proofs/CoreZero`. Leave witnesses and
other rotation branches untouched. If further lanes are needed,
isolate precise smaller lemmas, prove the implication and close as
many of the lemmas as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X196 check.sh`, commit named
files and use `swarm/sw sync X196` for the lane files.

## Setup

Astra xhigh, 6-7, 4 GB, worktree `~/Code/mhd_wt/X196`. Time limit
5 hours from 2026-12-14 20:59 EST.
