# Lean statement lane M174: track K2, places and the curve leaves

**Rules:** `rules/lean/STATEMENT_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Plan:** `rounds/R19/formalization_plan/plan.md`, track K, item 2 (K2), the statements only; `definitions.md`,
file #9. The sources of each node: its row in `nodes.md` and `swarm/sw facts show <id>`.

**Statements:**
- Definitions: `QS/Defs/Places.lean` (`definitions.md` #9). This lane owns it; write no other `QS/Defs/` file.
- The place lemma [b3997828], **careful**.
- [58f63063] in M158's fan form at h_F ≠ 0, **light**.
- The leaves of [c398917b] (alt. 1-3) and of [90f798f4], **light**: the statements their certificates (M152, M155,
  X73) will prove.
- If the leaves compose to the frozen `QS.TCurve` and `QS.TConstCurv`, that composition, **light**, as
  `QS.TStar4OfParts` does for `QS.TStar4`.
- Lean names and file names are yours to choose.

**Decisions already taken:**
- Frozen files (rows with a sha256 in `lean/STATEMENTS.md`) are imported, never edited; among them
  `QS/Defs/TStarSystem.lean`, `QS/Defs/TStarPrimes.lean`, `QS.TCurve`, `QS.TConstCurv` (M170, `swarm/M170/`).
- Guards as in the frozen statements; everything at h_F = 0 is outside the route (S5's plan).
- The review tiers above are the user's choice (9 Dec).
- The proofs come later, through certificates (`certificates.md`): state conclusions in the problem's own objects,
  never in a checker's.
- Do not prove the statements, not even outside `QS/`. In `result.md`, say for each statement why you expect it to be
  true and which step is the delicate one.
- Running beside you, each in its own worktree: M175 (track H), X95 (track K3; owns `QS/Defs/TStarGradings.lean`),
  M173 (a measurement; nothing in `lean/`). None of you writes another's files.

**Small proofs:** the witnesses.

**Setup:** cores 8-11, memory 2 GB (`SW_MEM_GB=2 swarm/sw lean M174 …`; a statement file of the project checks in
about 1.5 GB), worktree `~/Code/mhd_wt/M174` (branch M174), time limit 4 h from the start in your prompt. If 2 GB is
not enough for a check you need, say so at once in your status line (`STATUS HH:MM | MEMORY: <which check, how much>
| ...`) and in your final message; never weaken a statement or skip a check to fit.
