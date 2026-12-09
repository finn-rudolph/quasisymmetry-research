# Lean statement lane M175: track H, levels and jet rows

**Rules:** `rules/lean/STATEMENT_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Plan:** `rounds/R19/formalization_plan/plan.md`, track H, items H1-H4, the statements only (no library proofs);
`definitions.md`, file #11 and the row "H (hierarchy)" of "What must exist before which lane starts". The sources of
each node: its row in `nodes.md` and `swarm/sw facts show <id>`.

**Statements:**
- Definitions: `Tube` and `Levels` (`definitions.md` #11), and the jet rows of levels 2-5 as data in M169's frozen
  format (`QS/Defs/CertPoly.lean`), written by a generator in `lean/gen/` that records its sources' sha256. This lane
  owns these files; write no other `QS/Defs/` file.
- [9229f3d5] (genuine rows, levels 3-5), **careful**.
- The (C1) jets and the multipoles, and the agreement of the frozen Q with χ's c₂ (plan.md, H2), **light**.
- [8af2d63b] in the form H4 needs, **light**; the frozen `QS.QZero` is its field form.
- If the plan's H2-H4 give them, the statements by which these discharge the frozen `QS.Level2`, `QS.Bridge` and
  `QS.QZero`, **light**.
- Lean names and file names are yours to choose.

**Decisions already taken:**
- Frozen files (rows with a sha256 in `lean/STATEMENTS.md`) are imported, never edited; among them M171's
  `FieldFunctions`, `Frames`, `Profile`, `AxisData`, `Level2`, `Bridge`, `QZero`, and M169's `CertPoly`, `CertCheck`.
- Use the frozen Q, K, g and constants; prove their agreement with the multipoles of χ, never redefine them
  (`definitions.md`). Read `swarm/M171/result.md` and `swarm/M171/REVIEW.md` on the Q convention and on `Bridge`.
- The review tiers above are the user's choice (9 Dec).
- Do not prove the statements, not even outside `QS/`. In `result.md`, say for each statement why you expect it to be
  true and which step is the delicate one.
- Running beside you, each in its own worktree: M174 (track K2; owns `QS/Defs/Places.lean`), X95 (track K3; owns
  `QS/Defs/TStarGradings.lean`), M173 (a measurement; nothing in `lean/`). None of you writes another's files.

**Small proofs:** the witnesses.

**Setup:** cores 12-15, memory 2 GB (`SW_MEM_GB=2 swarm/sw lean M175 …`; a statement file of the project checks in
about 1.5 GB, the frozen 380 KB row data in 1.4 GB), worktree `~/Code/mhd_wt/M175` (branch M175), time limit 4 h from
the start in your prompt. If 2 GB is not enough for a check you need (the jet data may not fit), say so at once in
your status line (`STATUS HH:MM | MEMORY: <which check, how much> | ...`) and go on with the rest; more memory frees
around 20:00. Never weaken a statement or skip a check to fit.
