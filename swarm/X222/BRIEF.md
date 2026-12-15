# Lean proof lane X222 · Signed limits on the pressure conic

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X222`. Keep the vacuum project intact.

## Assignment

For statement 20, prove `signed_limits`
in `QS/Proofs/ParticularAlgRadial.lean`. See [X199/result](../X199/result.md) and its
[referee report](../X199/REVIEW.md), including the references to the
original proofs and their reviews. Read X153 G and the modified residual
bound in X158. Work with the sign convention in ParticularAlgReverse.
Justify the limiting identities, including derivatives of all orders
specified there, and any field extensions or finite certificates.

Use new modules with prefix `QS/Proofs/AlgSignedLimit`.
Preserve the existing proofs, the other named targets, the witnesses
and all existing generators. If several lanes are needed, derive the
targets from precise smaller lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X222 check.sh`, commit named
files and use `swarm/sw sync X222` for the lane files.
