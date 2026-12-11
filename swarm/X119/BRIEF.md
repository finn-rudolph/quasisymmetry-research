# Lean proof lane X119: Q = 0 (R20, H3)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements:** the frozen `QZeroJets` (`QS/Statements/QZeroJets.lean`, light, `swarm/M175/REVIEW.md`),
`QZeroOfHierarchy` (`QS/Statements/QZeroOfHierarchy.lean`, light, `swarm/M175/REVIEW.md`) and `QZero_witness`
(`QS/Statements/QZero_witness.lean`, careful, `swarm/M171/REVIEW.md`); their proofs in `QS/Proofs/` are `sorry`.
Their sources are in `lean/STATEMENTS.md`; the English text of `QZero` and its witnesses: `lean/statements/QZero.md`.

**The natural-language proof:**
- `QZeroJets`: graph 8af2d63b, `swarm/X73/zero_quadrupole.md` (review `swarm/X73/REVIEW.md`), in the jet form of
  `swarm/M156/composition.tex` §1 (C6) and `statements/N_proof_nodes.md` §3 (L6).
- `QZeroOfHierarchy`: `swarm/M156/composition.tex` §4 Lemma `lem:orbit` (b) and §5, the chain
  `ProfileRelation → LevelTwo → Hierarchy → QZeroJets → QZero`.
- `QZero_witness`: helical fields, `swarm/M126/lane/result.md` §6.1 Lemma 6.1(iii); `QZero_witness_axis` (proved) is
  the model.
You may use every frozen statement through its `X.proof`, in particular `Hierarchy` (merged from X103; it rests on two
named lemmas a referee accepted, which is not your concern), `ChartIdentities`, `BridgeOfHierarchy`, `Level2`, and
every merged lemma and checker with its proved soundness theorem.

**Order:** `QZeroOfHierarchy` first if it is the short composition it looks like; then `QZeroJets`; then
`QZero_witness`.

**Decisions already taken:**
- Never edit a frozen file. If a statement is false as frozen, report it (`URGENT:`); prove the rest. A step you cannot
  close becomes a named `sorry` lemma with its exact statement and source, for a proof referee.
- Kernel only: nothing from `lean/README.md`, Forbidden. Data comes from a generator in `lean/gen/` recording the
  source sha256; lint it for the hash pitfall. A checked identity must not hold for any data.
- A check that needs more than about 8 GB runs on the cluster: write `MEMORY: CLUSTER CHECK <commit>` with the
  module names in your status line. Memory is not a design constraint (`lean/README.md`). The worktree's build has
  the cluster-built `QS.Proofs.ChartRowH04Division`: do not rebuild it locally.
- Running beside you, each in its own worktree: X112 (the threefolds), X117 (the regular leaves' lemmas), X118 (the
  stored certificates), and X116's referee (an Opus agent, on your cores). None of you writes another's files.

**Small proofs:** the proof is the task.

**Setup:** cores 4-7, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X119` (branch X119), time limit 3 h
from the start your log gives.
