# Lean proof lane X107: the top layer's input `QS.TopInputs` (R20, M1)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statement:** `QS.TopInputs`, `QS/Statements/TopInputs.lean`, frozen, light (`swarm/X96/REVIEW.md`); its proof file
`QS/Proofs/TopInputs.lean` is `sorry` now. It is the hypothesis `hTop` of the proved `QS.N_of_inputs_of_flowBox`
(`QS/Proofs/Endgame_of_inputs.lean`), and the one input of `QS.NOfInputs` that X101 left open.

**The natural-language proof:** `swarm/M156/composition.tex` §§2-3, the field step (`prop:field`) and the flow box
(`prop:box`, Proposition 8; S5's plan calls it 7); `statements/N_proof_nodes.md` §2 (F1); `swarm/X96/result.md` (why
the statement should be true, its delicate step); `swarm/X96/REVIEW.md` ("For the graph and other lanes": what a
proof needs); `swarm/M171/REVIEW.md` §§5-6 (the frame on all of ℝ, item A3); `rounds/R19/formalization_plan/plan.md`,
track M, items M1b, M1c. The frozen definitions: `QS/Defs/Space.lean`, `Curves.lean`, `Pairs.lean` and M171's
`FieldFunctions`, `Frames`, `Profile`, `AxisData`. Lemmas already proved about vacuum arcs and Bishop frames (X102):
`QS/Proofs/BishopTransport.lean`, `VacuumGradient.lean`, `VacuumVolume.lean`, `VacuumArcCalculus.lean`,
`ProfilePartials.lean`, `FirstFibreCoefficients.lean`. You may use every frozen statement through its `X.proof`,
proved or still `sorry`.

**Decisions already taken:**
- Never edit a frozen file. If `TopInputs` is false as frozen, or needs a hypothesis its consumer cannot supply,
  report it (`URGENT:`) with the statement you propose; prove the rest.
- Kernel only: nothing from `lean/README.md`, Forbidden (no `native_decide`, `decide +native`, `Lean.ofReduceBool`).
- General lemmas (curves, frames, ODEs, reparametrization) go to new files under `QS/Lib/`, public, with names that
  say what they are: later lanes will reuse them.
- Running beside you, each in its own worktree: X103 (track H), X105 (`TCore`'s composition statement), X106 (the
  stored certificates as Lean data). None of you writes another's files.

**Small proofs:** the proof is the task.

**Setup:** cores 4-7, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X107` (branch X107), time limit 4 h
from the start your log gives. If 3 GB is not enough for a check you need, say so at once in your status line
(`STATUS HH:MM | MEMORY: <which check, how much> | ...`) and in `result.md`; never weaken a statement or skip a check
to fit.
