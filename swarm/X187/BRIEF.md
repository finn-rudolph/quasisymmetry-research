# Lean proof lane X187 · The two remaining Frenet identities

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X187`. Keep the vacuum project intact.

## Assignment

Prove `QS.ResonantBand.jet_energy` and `jet_moment` in
`QS/Proofs/ResonantBandJets.lean`. These are the last two steps of
[32](../../lean-pressure/statements/ResonantAzimuthal.md). Start from
[M252](../M252/result.md) and [the review](../M252/REVIEW.md).
See also M240's review, S6 through line 728, Q5 §§3a–b and
[the calculation](../../rounds/R22/strategy/review/moments.md).
M252's symbolic work is guidance. Establish the claims in Lean from
the given hypotheses. Keep the local assumptions and check both signs.

Use new helper modules prefixed `QS/Proofs/ResonantJet`. Leave the
rest of 32 and its witness unchanged. Avoid dependencies on 33–35 and 40.
Check the final axiom list of 32.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X187 check.sh`, commit named
files and use `swarm/sw sync X187` for the lane files.

## Setup

Astra xhigh, 4-5, 4 GB, worktree `~/Code/mhd_wt/X187`. Time limit
5 hours from 2026-12-14 19:54 EST.
