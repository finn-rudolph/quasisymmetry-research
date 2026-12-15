# Lean proof lane X193 · Rotation when the binormal is the kernel

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X193`. Keep the vacuum project intact.

## Handoff

Continue 38 from the three local estimates. The user switched to Astra. Your checkout reuses the directory
of M256, now on branch X193. Read [the prior notes](../M256/NOTES.md)
and inspect the current code before continuing. M256's last work stopped
between commands. Some Lean files are unfinished and any earlier result
is provisional. Preserve useful work and verify it. Keep your notes,
result and any new scripts in `swarm/X193/`. The old lane has stopped.

## Assignment

Prove [38](../../lean-pressure/statements/BinormalKernelRotation.md)
in `QS/Proofs/BinormalKernelRotation.lean`. Read X184/result and review,
X154/rank_one and review §3, X164/audit §4 and
[M247](../M247/result.md). Use the shared variation identities.
Keep the rank-one kernel hypothesis on the entire circle, both
possible signs, and constant pressure. No hypothesis on the mixed
cubic. State where the source needs any estimates also used for 37.

Use new modules prefixed `QS/Proofs/CoreBinormal` for helpers.
Do not edit the witness or the shared variation identities. Leave
the other rotation branches to their lanes. If multiple lanes are
needed, prove the implication from precise smaller lemmas and close
as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X193 check.sh`, commit named
files and use `swarm/sw sync X193` for the lane files.

## Setup

Astra xhigh, 14-15, 4 GB, worktree `~/Code/mhd_wt/M256` on X193.
Time limit 4 hours from 2026-12-14 19:46 EST.
