# Lean proof lane M253 · Higher order reconstruction for the physical rank one disk

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M253`. Keep the vacuum project intact.

## Assignment

Prove `QS.RankDisk.reconstructed` for
[12](../../lean-pressure/statements/RankOneDisk.md) in
`QS/Lib/RankDiskPhysical.lean`. See [M244](../M244/result.md#the-remaining-open-lemmas-unchanged-preserved-with-their-consumers),
[M225's review §3](../M225/REVIEW.md#3-reconstructed),
its cited sources and the helpers of M244. Preserve both kernel orientations and the
actual definition of the free coefficient in each. Use the already
proved linear terms. Keep intermediate identities reusable in the later
proof of `rows`.

Prioritize the induction and precise links from the physical derivatives
to the recurrence. Prove as many steps as possible. Work in the given
lemma, its imports and documentation, with new modules prefixed
`QS/Lib/RankDiskReconstruct`. Leave the other open lemmas unchanged.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M253 check.sh`, commit named
files and use `swarm/sw sync M253` for the lane files.

## Setup

Opus xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/M253`. Time limit
5 hours from 2026-12-14 18:19 EST.
