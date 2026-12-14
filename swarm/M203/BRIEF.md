# Lean proof lane M203 · Field strength and pairing near the axis

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M203`. Keep the vacuum project intact.

## Assignment

Prove frozen [companion 04](../../lean-pressure/statements/AxialStrength.md)
in `QS/Proofs/AxialStrength.lean`. See the [plan](../../rounds/R24/formalization/companions.md),
[5a3f3149](../../knowledge/graph/5a3f3149.md), X162/geometry §2 and REVIEW,
S6 Appendix C and Q5 §2a, X164/audit §2, X174/result and REVIEW. The
input is any action on the punctured solid. Preserve this scope through
the proof. Use the library from M194 and M198 as helpful.

Include constant pressure. Track all uses of estimates on the small leaves.
Use no assumption of regular action data across the axis or of a regular
label there. Prioritize reusable results for 05–07. Leave the witness to
a separate lane. Name helper modules with the prefix `AxialStrength`.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M203 check.sh`, commit named
files and use `swarm/sw sync M203` for the lane files.

## Setup

Opus xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/M203`. Time limit
5 hours from 2026-12-14 05:35 EST.
