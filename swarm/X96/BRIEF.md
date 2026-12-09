# Lean statement lane X96: the top layer's input `QS.TopInputs`

**Rules:** `rules/lean/STATEMENT_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Plan:** `rounds/R19/formalization_plan/plan.md`, track M, item 1 (M1a), the field step and the flow box only.

**Statements**, all **light**:
- `QS.TopInputs`: the hypothesis `hTop` of the proved `QS.N_of_inputs_of_flowBox` (`lean/QS/Proofs/Endgame_of_inputs.lean`,
  M171) as its own statement, in the form M171's referee recommends (`swarm/M171/REVIEW.md`, item A3: the frame on all
  of ℝ). Sources: M156 `swarm/M156/composition.tex`, the field step (Proposition 6) and the flow box (`\label{prop:box}`;
  S5's plan calls it Proposition 7); `statements/N_proof_nodes.md` §2 (F1); `swarm/M171/result.md`.
- If it reads better, `TopInputs` as the conjunction of two statements (the field step, the flow box), each in its own
  file.
- The composition `TopInputs → NOfInputs` (through `QS.N_of_inputs_of_flowBox`), stated, not proved.
- Lean names and file names are yours to choose.

**Decisions already taken:**
- Frozen files (rows with a sha256 in `lean/STATEMENTS.md`) are imported, never edited; among them M171's
  `FieldFunctions`, `Frames`, `Profile`, `AxisData`, `NOfInputs`, and `QS/Proofs/Endgame_of_inputs.lean`.
- The review tier is the user's choice (9 Dec): light.
- Do not prove the statements, not even outside `QS/`. In `result.md`, say for each statement why you expect it to be
  true (M156's proof) and which step is the delicate one.
- Running beside you: M174 (track K2, its own worktree), M176 (a research lane), and referees of finished lanes. None
  of you writes another's files.

**Small proofs:** the witnesses.

**Setup:** cores 0-1, memory: your scope's cap of 2 GB, Lean included (a statement file of the project checks in about
1.5 GB; run Lean with `LEAN_NUM_THREADS=1`), worktree `~/Code/mhd_wt/X96` (branch X96), time limit 3 h from the start
your log gives. If 2 GB is not enough for a check you need, say so at once in your status line (`STATUS HH:MM |
MEMORY: <which check, how much> | ...`) and in result.md; never weaken a statement or skip a check to fit.
