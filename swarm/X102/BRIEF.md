# Lean proof lane X102: the levels (R20, track H, H1)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements** (all frozen, light, brief M175; their proof files in `lean/QS/Proofs/` are `sorry` now):
- `QS.ProfileRelation`, `QS/Statements/ProfileRelation.lean`. Source: `swarm/M145/hierarchy.md` §1 (2).
- `QS.LevelTwo`, `QS/Statements/LevelTwo.lean`. Source: `swarm/M145/hierarchy.md` §3, Level 2, (11)
  (= `swarm/M126/lane/result.md` §4.2 Theorem 3(a); `swarm/M156/composition.tex` §1 (C2)).
- `QS.Level2OfLevels`, `QS/Statements/Level2OfLevels.lean`: `ProfileRelation → LevelTwo → Level2`. Source:
  `rounds/R19/formalization_plan/plan.md`, track H, H2.

**The natural-language proofs:** the sources above; `swarm/M175/result.md` §4 (why each statement should be true and
its delicate step); `swarm/M175/REVIEW.md` §4 (the referee checked that the glue of `Level2OfLevels` goes through)
and §6; `swarm/M171/REVIEW.md` §6 (how the frozen definitions serve the hierarchy). The frozen definitions:
`QS/Defs/Levels.lean` (M175; English text `lean/statements/GenuineRows.md`) and M171's `FieldFunctions`, `Frames`,
`Profile`, `AxisData`. Lemmas already proved by M175: `QS/Proofs/GenuineRows_witness_levels.lean`,
`GenuineRows_witness.lean` (e.g. `isLevel_of_isProfile`). You may use every frozen statement through its `X.proof`,
proved or still `sorry`.

**Decisions already taken:**
- Off this lane: `Multipoles` and `QuadrupoleIsC2` (no file on `QS.N`'s tree uses them; the user, 10 Dec) and
  `GenuineRows` (`swarm/M175/REVIEW.md` §4).
- X103 runs beside you on the same `QS/Defs/Levels.lean` (`Hierarchy`, levels 3-5). Lemmas you prove about levels
  in general may serve it later: make them public, in new files under `QS/Lib/` or a lemma file in `QS/Proofs/`,
  with names that say what they are.
- X101 composes `QS.Level2` from `Level2OfLevels`: do not write `QS/Proofs/Level2.lean`.
- Kernel only: nothing from `lean/README.md`, Forbidden (no `native_decide`, `decide +native`, `Lean.ofReduceBool`).
- Running beside you, each in its own worktree: X101 (the compositions), X103 (`ChartIdentities`,
  `BridgeOfHierarchy`, `Hierarchy`), X104 (the soundness of kinds 7 and 8). None of you writes another's files.

**Small proofs:** the proofs are the task.

**Setup:** cores 4-7, memory: your scope's cap of 2 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X102` (branch X102), time limit 4 h
from the start your log gives. If 2 GB is not enough for a check you need, say so at once in your status line
(`STATUS HH:MM | MEMORY: <which check, how much> | ...`) and in `result.md`; never weaken a statement or skip a check
to fit.
