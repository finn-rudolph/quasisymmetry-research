# Lean proof lane M255 · Rotation from the binormal trace

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M255`. Keep the vacuum project intact.

## Assignment

Prove [37](../../lean-pressure/statements/BinormalTraceRotation.md)
in `QS/Proofs/BinormalTraceRotation.lean`. Read the source map in
X184/result and its review, X154/continuation §§1–4 and review §2,
X164/audit §4, and [M247](../M247/result.md). Use M247's shared
variation identities. Leave them unchanged. Respect the test at one
point of the core and the full smooth, constant-pressure-inclusive
setting. Do not assume any of 36, 38, 39 or 40 as a theorem.

Use new modules prefixed `QS/Proofs/CoreTrace` for helpers.
If multiple lanes are needed, give the implication from precise smaller
lemmas and close as many as possible. Separate reusable local estimates
and the passage from flatness to equality. Leave the witness untouched.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M255 check.sh`, commit named
files and use `swarm/sw sync M255` for the lane files.

## Setup

Opus xhigh, 6-7, 4 GB, worktree `~/Code/mhd_wt/M255`. Time limit
5 hours from 2026-12-14 19:00 EST.
