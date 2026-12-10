# Lean proof lane X101: the compositions on `QS.N`'s tree (R20, P1)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements** (all frozen; their proof files in `lean/QS/Proofs/` are `sorry` now; tiers from `lean/STATEMENTS.md`):
- `QS.N`, `QS/Statements/N.lean`, careful (N); English text `lean/statements/N.md`. From the frozen composition
  `QS.NOfInputs` and its inputs.
- `QS.NOfInputs`, `QS/Statements/NOfInputs.lean`, light. From `QS.NOfInputsOfTopInputs` and `QS.TopInputs`.
- `QS.NOfInputsOfTopInputs`, `QS/Statements/NOfInputsOfTopInputs.lean`, light. Its proof: `swarm/X96/REVIEW.md`,
  "For the graph and other lanes" (through the proved `QS.N_of_inputs_of_flowBox`, `QS/Proofs/Endgame_of_inputs.lean`).
- `QS.TStar4`, careful (English `lean/statements/TStar4.md`). From the proved `QS.TStar4OfParts`
  (`QS/Proofs/TStar4OfParts.lean`) and its parts.
- `QS.TCurve`, `QS.TConstCurv`, careful (English `lean/statements/TCurve.md`, `TConstCurv.md`). From
  `QS.TCurveOfLeaves`, `QS.TConstCurvOfLeaves` (`swarm/M174/REVIEW.md`) and their leaves.
- `QS.Level2`, `QS.Bridge`, `QS.QZero`, careful (English `lean/statements/Level2.md`, `Bridge.md`, `QZero.md`). From
  `QS.Level2OfLevels`, `QS.BridgeOfHierarchy`, `QS.QZeroOfHierarchy` (`swarm/M175/REVIEW.md` §4) and their inputs.

Sources: each row's `source` column in `lean/STATEMENTS.md`; `rounds/R20/proof_plan.md` (lane P1);
`rounds/R19/RESULTS.md` §2. You may use every frozen statement through its `X.proof`, proved or still `sorry`.

**Decisions already taken:**
- Each proof is a composition of frozen statements' `X.proof`. Prove nothing below them: the inputs (`TopInputs`,
  `TCore`, the leaves of the curve compositions, the levels and the hierarchy) belong to other lanes; leave their
  proof files untouched. Afterwards `lean/check.sh`'s status table should show `QS.N.proof` resting on exactly
  those inputs' `sorry`: list them in `result.md`.
- `QS.TCore` stays `sorry`: its own composition statement is not written yet (a statement lane after this one).
- If a composition does not typecheck because a frozen statement does not fit its consumer (a hypothesis's form,
  an argument's order, universe levels), that is a finding: report it with the statement you propose, `URGENT:` if
  it touches a careful statement. Never edit a frozen file.
- Kernel only: nothing from `lean/README.md`, Forbidden (no `native_decide`, `decide +native`, `Lean.ofReduceBool`).
- Running beside you, each in its own worktree: X102 (`ProfileRelation`, `LevelTwo`, `Level2OfLevels`), X103
  (`ChartIdentities`, `BridgeOfHierarchy`, `Hierarchy`), X104 (the soundness of kinds 7 and 8). None of you writes
  another's files.

**Small proofs:** the compositions are the task.

**Setup:** cores 0-3, memory: your scope's cap of 2 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X101` (branch X101), time limit 1 h
from the start your log gives. If 2 GB is not enough for a check you need, say so at once in your status line
(`STATUS HH:MM | MEMORY: <which check, how much> | ...`) and in `result.md`; never weaken a statement or skip a check
to fit.
