# Lean proof lane M257 · Formal agreement with rotation on the core

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M257`. Keep the vacuum project intact.

## Assignment

Prove [36](../../lean-pressure/statements/FormalRotation.md)
in `QS/Proofs/FormalRotation.lean`. Start with X184/result and its
review, X154/circle (80)–(83) and review §1, and the companion's
cited sources. Check both conclusions, including the averaged
defect. Use the given density hypothesis and allow closed field
lines and constant pressure. Keep a single orientation throughout.

Use new modules prefixed `QS/Proofs/CoreFormal` for helpers.
Do not edit the witness or depend on CircleTube. Separate the
geometric first steps from the all-orders argument. If multiple lanes
are needed, prove the implication from precise smaller lemmas and
close as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M257 check.sh`, commit named
files and use `swarm/sw sync M257` for the lane files.

## Setup

Opus xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/M257`. Time limit
5 hours from 2026-12-14 19:23 EST.
