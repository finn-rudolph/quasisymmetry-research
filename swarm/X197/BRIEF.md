# Lean proof lane X197 · The meridional frame near a zero pairing torus

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X197`. Keep the vacuum project intact.

## Assignment

Build the common meridional frame and reference estimates for the
two open mode lemmas of [34](../../lean-pressure/statements/ZeroPairingJoin.md).
Start with [M250's first two follow-ups](../M250/result.md#suggested-next-steps-for-a-successor-lane),
[the review and corrections](../M250/REVIEW.md#gaps-corrections-and-frozen-statements),
X155/continuation §§1–2 and its review. Use the frame order from
X155, taking care of the sign flagged in the referee report. Check
both sides of the joining torus. Aim to supply the common inputs to
the fixed and high mode arguments under the current hypotheses.

Use new modules prefixed `QS/Proofs/ZeroJoinMeridian`. Correct the
related comments in ZeroJoinFrame. Preserve the proved results and
leave the two mode lemmas themselves for separate lanes. Do not assume
the shortcut discussed in the isodynamic aside.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X197 check.sh`, commit named
files and use `swarm/sw sync X197` for the lane files.

## Setup

Astra xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/X197`. Time limit
5 hours from 2026-12-14 21:02 EST.
