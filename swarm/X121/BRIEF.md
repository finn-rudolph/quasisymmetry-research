# Lean proof lane X121: the surfaces' five lemmas, continued (R20, K4a)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements:** X111 (merged) proved `PlaceLeaf`, `PlaceShiftTX` and `NoSurfaceOfLeaves`, and reduced
`OneSlopeSurface`, `NoSurfaceAlgCentre`, `NoLogPoleTX` and `GermTypeIIFirst` (frozen, light, `swarm/X98/REVIEW.md`) to
five named `sorry` lemmas in `QS/Proofs/`; your task is to prove those lemmas:
`stationarySlope_chart_rows` (`OneSlopeSurface.lean`), `algebraicCentre_positionPole` (`NoSurfaceAlgCentre.lean`),
`scaledLogPole_rows` (`NoLogPoleTX.lean`), `typeII_canonical_chart` and `typeII_canonical_row_coefficients`
(`GermTypeIIFirst.lean`). What each says, its source and what it needs: `swarm/X111/result.md`; the proof referee's
verdicts (all five exact, the first and last true, the others plausibly true), the work each needs, and its
hypotheses' supply: `swarm/X111/REVIEW.md` §3.

**The natural-language proof:** the sources each lemma names in X111's result and REVIEW (`swarm/M176/K4_sheet.md`
§§2.7, 3 among them). You may use every frozen statement through its `X.proof`, and every merged lemma: X109's place
lemma, X111's `QS/Lib/` and proofs, the checkers with their proved soundness theorems `Cert*Sound`, and
`EightRowsAreFour` (proved by X115; `algebraicCentre_positionPole` needs it, REVIEW §2).

**Order:** cheapest first, as the referee judged them: `stationarySlope_chart_rows`,
`typeII_canonical_row_coefficients`, `scaledLogPole_rows`; then `typeII_canonical_chart` and
`algebraicCentre_positionPole` (both large).

**Decisions already taken:**
- The named lemmas are not frozen: you may restate one (smaller, exact) or split it, and say so in result.md.
- Never edit a frozen file. If a statement is false as frozen, report it (`URGENT:`); prove the rest. A step you cannot
  close stays a named `sorry` lemma with its exact statement and source, for a proof referee.
- Kernel only: nothing from `lean/README.md`, Forbidden. Data comes from a generator in `lean/gen/` recording the
  source sha256; lint it for the hash pitfall. A checked identity must not hold for any data.
- A check that needs more than about 8 GB runs on the cluster: write `MEMORY: CLUSTER CHECK <commit>` with the
  module names in your status line. Memory is not a design constraint (`lean/README.md`).
- Running beside you, each in its own worktree: X118 (the stored certificates), X119 (Q = 0), X120 (kinds 9 and 13
  soundness), and X117's proof referee (an Opus agent, on your cores). None of you writes another's files.

**Small proofs:** the proof is the task.

**Setup:** cores 0-3, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X121` (branch X121), time limit 4 h
from the start your log gives.
