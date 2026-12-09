# Lean statement lane X95: track K3, threefolds and N = 0

**Rules:** `rules/lean/STATEMENT_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Plan:** `rounds/R19/formalization_plan/plan.md`, track K, item 3 (K3), the statements only; `definitions.md`,
file #10. The sources of each node: its row in `nodes.md` and `swarm/sw facts show <id>`.

**Statements**, all **light**:
- Definitions: `QS/Defs/TStarGradings.lean` (`definitions.md` #10). This lane owns it; write no other `QS/Defs/` file.
- [bd5c8b3e], [beca9ab9], [5d4db2d5], [fa81b4a3] (N = 0), [80f59c90], [0d40f6e8], [1955b97f], in the forms
  plan.md's K3 names.
- Lean names and file names are yours to choose.

**Decisions already taken:**
- Frozen files (rows with a sha256 in `lean/STATEMENTS.md`) are imported, never edited; among them
  `QS/Defs/TStarSystem.lean`, `QS/Defs/TStarPrimes.lean`, `QS.TCore` (M170, `swarm/M170/`).
- Guards as in the frozen statements; everything at h_F = 0 is outside the route (S5's plan).
- The review tier is the user's choice (9 Dec): light.
- The proofs come later, through certificates (`certificates.md`): state conclusions in the problem's own objects,
  never in a checker's.
- Do not prove the statements, not even outside `QS/`. In `result.md`, say for each statement why you expect it to be
  true and which step is the delicate one.
- Running beside you, each in its own worktree: M174 (track K2; owns `QS/Defs/Places.lean`), M175 (track H), M173 (a
  measurement; nothing in `lean/`). None of you writes another's files.

**Small proofs:** the witnesses.

**Setup:** cores 0-3, memory: your scope's cap of 2 GB, Lean included (a statement file of the project checks in
about 1.5 GB), worktree `~/Code/mhd_wt/X95` (branch X95), time limit 3 h from the start your log gives. If 2 GB is
not enough for a check you need, say so at once in your status line (`STATUS HH:MM | MEMORY: <which check, how much>
| ...`) and in result.md; never weaken a statement or skip a check to fit.
