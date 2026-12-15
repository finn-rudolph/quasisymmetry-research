# Lean proof lane X207 · The uniform high mode bound at zero pairing

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X207`. Keep the vacuum project intact.

## Assignment

Prove `QS.zeroJoin_high_modes` of
[34](../../lean-pressure/statements/ZeroPairingJoin.md). Read X197
and X206 results, M250/result and review, X155/continuation §4, its
determinant and geometry arguments and the review. Check the order
of the quantifiers on the cutoff, tolerance and width. Reuse the
proved meridional inputs and M191's results where applicable.

Use modules with prefix `QS/Proofs/ZeroJoinHigh`. Preserve the fixed
mode proof, all witnesses and existing generators. If the full argument
takes several lanes, derive the target from precise smaller lemmas
and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X207 check.sh`, commit named
files and use `swarm/sw sync X207` for the lane files.

## Setup

Astra xhigh, 4-5, 4 GB, worktree `~/Code/mhd_wt/X207`. Time limit
5 hours from 2026-12-15 03:54 EST.
