# Lean proof lane M236 · The convergent label in the signed example

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M236`. Keep the vacuum project intact.

## Assignment

Prove `QS.ZeroMomentExample.exists_meridianLabel` in
`QS/Proofs/ZeroMomentExampleMeridian.lean`. Use [the report](../M224/result.md)
and [its review](../M224/REVIEW.md#the-one-new-sorry). This is the analytic
existence step for the [09 example](../../lean-pressure/statements/ZeroHessianMoments.md)
and the signed quartic test in 39. Check X154/finite_control (87)–(89)
and its review on convergence. Keep the specified nondegenerate Hessian
explicit. The PDE alone admits degenerate solutions.

Give an actual smooth solution on a neighborhood. Separate any
necessary coefficient recurrence from convergence and evaluation. If
a step must be left open, give the exact hypotheses and the references
for that step. Preserve the caller and all frozen files. Limit edits to
the open lemma with imports and documentation. Use new helper modules
prefixed `MeridianLabel`.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M236 check.sh`, commit named
files and use `swarm/sw sync M236` for the lane files.

## Setup

Opus xhigh, 12-13, 4 GB, worktree `~/Code/mhd_wt/M236`. Time limit
5 hours from 2026-12-14 15:01 EST.
