# Lean proof lane X103: the expansion behind `Bridge` (R20, track H, H2)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements** (all frozen, light, brief M175; their proof files in `lean/QS/Proofs/` are `sorry` now), in this
order (the user, 10 Dec):
1. `QS.ChartIdentities`, `QS/Statements/ChartIdentities.lean`. Source: `swarm/M156/composition.tex` §1 (C3)(ii);
   X88 §1 (graph d25aee00); `statements/N_proof_nodes.md` §4 (R1). `swarm/M175/REVIEW.md`, ambiguity A1: the four
   row identities, with their units, were tested exactly at four random points, not proved; the proof lane must
   certify them on the C3 = W11 = 0 jets.
2. `QS.BridgeOfHierarchy`, `QS/Statements/BridgeOfHierarchy.lean`:
   `ProfileRelation → LevelTwo → Hierarchy → ChartIdentities → Bridge`. Source: `rounds/R19/formalization_plan/plan.md`,
   track H, H3; `swarm/M156/composition.tex` §4, Lemma `lem:orbit` (a); `swarm/M175/REVIEW.md` §4 (the referee
   checked that the glue goes through, and names its delicate step).
3. `QS.Hierarchy`, `QS/Statements/Hierarchy.lean`. Source: `swarm/M145/hierarchy.md`, Theorem (H) at n = 3, 4, 5,
   from (13) and Lemma M in both directions (`swarm/M175/REVIEW.md` §4: neither Lemma L/K nor (16) is needed);
   `swarm/M156/composition.tex` §1 (C3)(i); graph 64f35a61, c0286807.

**The natural-language proofs:** the sources above; `swarm/M175/result.md` §4 (why each statement should be true and
its delicate step) and §5 (the checks made); `swarm/M175/REVIEW.md` §§4, 6; `swarm/M171/REVIEW.md` §6. The frozen
definitions: `QS/Defs/Levels.lean` (English text `lean/statements/GenuineRows.md`), `QS/Defs/TStarSystem.lean`,
M171's `FieldFunctions`, `Frames`, `Profile`, `AxisData`. The data: `QS/Data/JetRows*.lean`, written by
`lean/gen/jet_rows.py` (their register rows give the sources). Lemmas already proved by M175:
`QS/Proofs/GenuineRows_witness_levels.lean`, `GenuineRows_witness.lean`. You may use every frozen statement through
its `X.proof`, proved or still `sorry`.

**Decisions already taken:**
- `GenuineRows` is off `QS.N`'s path (`swarm/M175/REVIEW.md` §4): not this lane's.
- X102 runs beside you on the same `QS/Defs/Levels.lean`, proving `ProfileRelation`, `LevelTwo`, `Level2OfLevels`:
  use those through their `X.proof`; do not write their proof files. Lemmas you prove about levels in general: make
  them public, in new files under `QS/Lib/` or a lemma file in `QS/Proofs/`, with names that say what they are.
- X101 composes `QS.Bridge` from `BridgeOfHierarchy`: do not write `QS/Proofs/Bridge.lean`.
- Kernel only: nothing from `lean/README.md`, Forbidden (no `native_decide`, `decide +native`, `Lean.ofReduceBool`).
  Before a kernel check of large data, read `lean/README.md`, Data.
- Running beside you, each in its own worktree: X101 (the compositions), X102 (the levels), X104 (the soundness of
  kinds 7 and 8). None of you writes another's files.

**Small proofs:** the proofs are the task.

**Setup:** cores 8-11, memory: your scope's cap of 2 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X103` (branch X103), time limit 4 h
from the start your log gives. If 2 GB is not enough for a check you need, say so at once in your status line
(`STATUS HH:MM | MEMORY: <which check, how much> | ...`) and in `result.md`; never weaken a statement or skip a check
to fit.
