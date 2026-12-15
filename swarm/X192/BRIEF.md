# Lean proof lane X192 · Rotation from the binormal trace

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X192`. Keep the vacuum project intact.

## Handoff

Continue 37 from the cubic injectivity calculation. The user switched to Astra. Your checkout reuses the directory
of M255, now on branch X192. Read [the prior notes](../M255/NOTES.md)
and inspect the current code before continuing. M255's last work stopped
between commands. Some Lean files are unfinished and any earlier result
is provisional. Preserve useful work and verify it. Keep your notes,
result and any new scripts in `swarm/X192/`. The old lane has stopped.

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
issue promptly. Run `swarm/sw lean-pressure X192 check.sh`, commit named
files and use `swarm/sw sync X192` for the lane files.

## Setup

Astra xhigh, 6-7, 4 GB, worktree `~/Code/mhd_wt/M255` on X192.
Time limit 4 hours from 2026-12-14 19:46 EST.
