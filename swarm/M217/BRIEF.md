# Lean proof lane M217 · Assemble circularity for a zero primitive Hessian

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M217`. Keep the vacuum project intact.

## Assignment

Prove [11](../../lean-pressure/statements/ZeroHessianCircle.md),
`QS.ZeroHessianCircle.proof` and `QS.ZeroHessianCircle_witness.proof`
in `QS/Proofs/ZeroHessianCircle{,_witness}.lean`. See the circularity
part of [fbde3d73](../../knowledge/graph/fbde3d73.md), X156/result
items 1–3, REVIEW verdicts 5–6, X162/geometry §3, X164/audit §2 and
their reviews, and [X176](../X176/result.md) and its REVIEW.

Use the frozen 08–10 as stated. Work through the normalizations,
including the flat primitive case. Keep the dependency on open proofs
in 09 and 10 explicit in your report. For the witness use the actual
specified examples and see M206's rotation library. Prefix new helper
modules with `ZeroCircle`. Leave the other main and witness files alone.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M217 check.sh`, commit named
files and use `swarm/sw sync M217` for the lane files.

## Setup

Opus xhigh, 14-15, 4 GB, worktree `~/Code/mhd_wt/M217`. Time limit
5 hours from 2026-12-14 11:07 EST.
