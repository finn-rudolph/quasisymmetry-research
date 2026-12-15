# Lean proof lane X227 · End behavior for a moving transverse kernel

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X227`. Keep the vacuum project intact.

## Assignment

For statement 13, prove the five remaining `Path` lemmas
in `QS/Proofs/TransverseInvTests.lean`. See [X204/result](../X204/result.md) and its
[referee report](../X204/REVIEW.md), including the references to the
original proofs and their reviews. Read X204/ROUTE and the X157 material.
Use the exact hypotheses for the two ends. Check the exceptional
exponents and the quantifiers in the lift. Take account of corrected
normalizations and the existing finite tests. If needed split the
remaining unproved tests into independent downstream modules for
separate follow-ups. Leave TransverseInvPath untouched.

Use new modules with prefix `QS/Proofs/TransverseEnd`.
Preserve the existing proofs, the other named targets, the witnesses
and all existing generators. If several lanes are needed, derive the
targets from precise smaller lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X227 check.sh`, commit named
files and use `swarm/sw sync X227` for the lane files.
