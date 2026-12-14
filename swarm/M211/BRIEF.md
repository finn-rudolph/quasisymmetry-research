# Lean proof lane M211 · Transverse Hessian ranks of the critical primitive

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M211`. Keep the vacuum project intact.

## Assignment

Prove [06](../../lean-pressure/statements/PrimitiveRanks.md)
`QS.PrimitiveRanks.proof` in `QS/Proofs/PrimitiveRanks.lean`.
Read X162/geometry §3, X164/audit §2, S6 Appendix C, Q5 §§2b–c and the
four graph entries at the head of the English statement. Read X174's
report and REVIEW. Use the frozen 03 with the given extended action
as in [the plan](../../rounds/R24/formalization/companions.md#from-the-leaves-to-the-core).
See M194, M203 and any available results from M208 for reusable proofs.
Do not depend on an existence theorem for data already given.

Target the main theorem, leaving its witness to a separate lane.
Check the exact applications in 09, 12 and 17, especially the rank-zero
estimates and the orientation choices. Use `PrimitiveRank*` as prefix
for helper modules and record any further proof tasks explicitly.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M211 check.sh`, commit named
files and use `swarm/sw sync M211` for the lane files.

## Setup

Opus xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/M211`. Time limit
5 hours from 2026-12-14 09:10 EST.
