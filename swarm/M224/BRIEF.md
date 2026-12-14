# Lean proof lane M224 · Signed examples for the rank zero moments

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M224`. Keep the vacuum project intact.

## Assignment

Prove the [09 witness](../../lean-pressure/statements/ZeroHessianMoments.md#witnesses)
in `QS/Proofs/ZeroHessianMoments_witness.lean`. See [X176's review](../X176/REVIEW.md#for-the-proof-lanes),
its exact witness check, X154 on the convergent label, and the chart
and example proofs of M196, M206 and M217. Preserve the actual field
and all signs and quantifiers of the frozen witness, including the
ambiguity in the choice of shear. Keep the main proof in M216 separate.

Use new modules under `QS/Proofs/ZeroMomentExample*` or
`QS/Lib/ZeroMomentExample*`. Audit dependencies before any selective
port of general analytic lemmas.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M224 check.sh`, commit named
files and use `swarm/sw sync M224` for the lane files.

## Setup

Opus xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/M224`. Time limit
5 hours from 2026-12-14 12:41 EST.
