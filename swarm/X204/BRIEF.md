# Lean proof lane X204 · The transverse kernel invariants

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X204`. Keep the vacuum project intact.

## Assignment

Prove `QS.RankTransverse.movingInvariants` and `constantInvariants`
in `QS/Proofs/RankTransverseOpen.lean` for
[13](../../lean-pressure/statements/TransverseKernelRigidity.md).
Read M231/result and review, X157/disk, X177 and their reviews.
Use the correct V rows throughout. Inspect the reusable jet operations
from M245 and X190. Check both the constant and moving curvature cases.

Use new modules prefixed `QS/Proofs/TransverseInv` or
`QS/Lib/TransverseInv`. Preserve all witnesses, existing generators
and frozen files. If several lanes are needed, prove the implication
from precise smaller lemmas and close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X204 check.sh`, commit named
files and use `swarm/sw sync X204` for the lane files.

## Setup

Astra xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/X204`. Time limit
5 hours from 2026-12-14 22:08 EST.
