# Lean proof lane X212 · Excluding the first cubic

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X212`. Keep the vacuum project intact.

## Assignment

Prove [26](../../lean-pressure/statements/CubicFirstExclusion.md)
in `QS/Proofs/CubicFirstExclusion.lean`. Read X179/result §26 and
review, X152 V and X162’s review. Preserve the smooth interval
hypotheses. Use the frozen statements of 20 and 25 if needed.
Keep the two cubic harmonics and the residual term in the indicated
normalization. Distinguish statements on the actual smooth arc from
ones about formal jets at one center.

Use new modules starting with `QS/Proofs/CubicFirstExclusion` or
`QS/Lib/CubicFirstExclusion`. Keep other companion proofs, existing
generators and witnesses unchanged. Where several lanes are needed,
derive the target from precise smaller lemmas and prove as many as
possible. Identify the sources and dependencies of each open step.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X212 check.sh`, commit named
files and use `swarm/sw sync X212` for the lane files.

## Setup

Astra xhigh, 0-1, 5 GB, worktree `~/Code/mhd_wt/X212`. Time limit
5 hours from 2026-12-15 06:05 EST.
