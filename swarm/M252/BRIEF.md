# Lean proof lane M252 · Frenet moments on a resonant band

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M252`. Keep the vacuum project intact.

## Assignment

Prove `QS.ResonantBand.frenet_moment`, the only remaining lemma of
[32](../../lean-pressure/statements/ResonantAzimuthal.md). See
[M240](../M240/result.md) and [its review](../M240/REVIEW.md#check-of-the-moment-argument),
the complete S6 passage through line 728, Q5 §§3a–b and
[the moving-frame calculation](../../rounds/R22/strategy/review/moments.md).
Check signs for either orientation and include the spatial derivative of
the return. Reuse the current identities and the scalar results of M240.

Use the existing `QS/Proofs/ResonantBand*` proof files and new helpers
with that prefix. See the last paragraph before GAPs in M240's review
about moving the open lemma after its prerequisites. Maintain acyclic
imports, in particular independence from 33–35 and 40. Check the axiom
list of 32 after integration.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M252 check.sh`, commit named
files and use `swarm/sw sync M252` for the lane files.

## Setup

Opus xhigh, 14-15, 4 GB, worktree `~/Code/mhd_wt/M252`. Time limit
5 hours from 2026-12-14 18:09 EST.
