# Lean proof lane M250 · Continuation at zero pairing

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M250`. Keep the vacuum project intact.

## Assignment

Prove [34](../../lean-pressure/statements/ZeroPairingJoin.md) in
`QS/Proofs/ZeroPairingJoin.lean`. See X183 and its review, X155/continuation,
determinant, geometry, the X155 review and the references of the companion.
Check the uses of M191 and M197. Start with a precise assembly of the
global estimate and the conclusion from any necessary local lemmas,
and prove as many of these as possible in this lane. Account for the
full regular tori and the supplied flat agreement. Keep the proof
independent of 35 and 40.

Use the target and new modules prefixed `QS/Proofs/ZeroJoin`.
See [X186's rotation estimate](../X186/rotation.md) for potential reuse.
Where natural, separate the estimates from the proof that their inputs
hold. Keep the frozen theorem as the sole target. Any proposed extension
to isodynamic levels belongs in the report only.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M250 check.sh`, commit named
files and use `swarm/sw sync M250` for the lane files.

## Setup

Opus xhigh, 4-5, 4 GB, worktree `~/Code/mhd_wt/M250`. Time limit
5 hours from 2026-12-14 17:58 EST.
