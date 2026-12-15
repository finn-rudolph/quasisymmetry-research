# Lean proof lane X194 · Formal agreement with rotation on the core

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X194`. Keep the vacuum project intact.

## Handoff

Continue both conclusions of 36 from the first derivative calculation. The user switched to Astra. Your checkout reuses the directory
of M257, now on branch X194. Read [the prior notes](../M257/NOTES.md)
and inspect the current code before continuing. M257's last work stopped
between commands. Some Lean files are unfinished and any earlier result
is provisional. Preserve useful work and verify it. Keep your notes,
result and any new scripts in `swarm/X194/`. The old lane has stopped.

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
issue promptly. Run `swarm/sw lean-pressure X194 check.sh`, commit named
files and use `swarm/sw sync X194` for the lane files.

## Setup

Astra xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/M257` on X194.
Time limit 4 hours from 2026-12-14 19:46 EST.
