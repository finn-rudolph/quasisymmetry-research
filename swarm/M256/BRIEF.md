# Lean proof lane M256 · Rotation when the binormal is the kernel

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M256`. Keep the vacuum project intact.

## Assignment

Prove [38](../../lean-pressure/statements/BinormalKernelRotation.md)
in `QS/Proofs/BinormalKernelRotation.lean`. Read X184/result and review,
X154/rank_one and review §3, X164/audit §4 and
[M247](../M247/result.md). Use the shared variation identities.
Keep the rank-one kernel hypothesis on the entire circle, both
possible signs, and constant pressure. No hypothesis on the mixed
cubic. State where the source needs any estimates also used for 37.

Use new modules prefixed `QS/Proofs/CoreBinormal` for helpers.
Do not edit the witness or the shared variation identities. Leave
the other rotation branches to their lanes. If multiple lanes are
needed, prove the implication from precise smaller lemmas and close
as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M256 check.sh`, commit named
files and use `swarm/sw sync M256` for the lane files.

## Setup

Opus xhigh, 14-15, 4 GB, worktree `~/Code/mhd_wt/M256`. Time limit
5 hours from 2026-12-14 19:02 EST.
