# Lean proof lane M216 · Physical jets for the zero-Hessian moments

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M216`. Keep the vacuum project intact.

## Assignment

Prove [09](../../lean-pressure/statements/ZeroHessianMoments.md)
`QS.ZeroHessianMoments.proof` in `QS/Proofs/ZeroHessianMoments.lean`.
The source is [fa7660ff](../../knowledge/graph/fa7660ff.md),
X156/moments 1–212 and its REVIEW verdicts 1–3, Q5 review/moments,
the corrected S6 and X162 and X164 as cited in 09. Read X176/result
and its REVIEW for unit conventions, inputs and downstream tests.

Use the frozen rank and defect results on the given core data.
Keep the physical derivation independent of rigidity in 10. Preserve
the case of a vanishing quartic. Target the main proof. Prefix helper
modules with `ZeroMoment` and keep reusable spatial jet tools separate.
For any selective port follow the dependency audit in the implementation
plan first. Leave the witness to a separate lane.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M216 check.sh`, commit named
files and use `swarm/sw sync M216` for the lane files.

## Setup

Opus xhigh, 2-3, 4 GB, worktree `~/Code/mhd_wt/M216`. Time limit
5 hours from 2026-12-14 10:58 EST.
