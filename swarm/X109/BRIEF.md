# Lean proof lane X109: the place lemma (R20, K2a)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements** (all frozen, careful, brief M174; their proof files in `lean/QS/Proofs/` are `sorry` now; English text
`lean/statements/PlaceLemma.md`, statements 1-5 and its witnesses):
- `QS.PlaceGraded`, `QS.PlaceInduced`, `QS.PlaceShift`, `QS.PlaceRamified`, `QS.PlaceStatic`, `QS.PlaceLeading`,
  `QS.PlaceCurve`, `QS.PlaceRegular`, `QS.PlaceTaylor`, `QS.PlaceTwisted` (`QS/Statements/<name>.lean`).
- The witnesses `QS.PlaceCurve_witness`, `QS.PlaceLemma_witness`, `QS.PlaceLemma_witness_regular`,
  `QS.PlaceLemma_witness_transversal` (M174 REVIEW, A6: stated, not yet proved; "not small").

Sources: the register's `source` column of each row; the place lemma [b3997828] (`swarm/sw facts show b3997828`):
`swarm/M152/lemma.md` (Lemma 0, the clauses), `swarm/M155/lemma_addendum.md` (clause T). The definitions:
`QS/Defs/Places.lean`, `TStarGradings.lean`, `TStarChart.lean`, `TStarSystem.lean`.

**The natural-language proof:** the lemma files above; `swarm/M174/result.md` (readings; why each statement should
be true); `swarm/M174/REVIEW.md` (§§2-3, the ambiguities A1-A6 as decided, §8 "What bears on other lanes"). You may
use every frozen statement through its `X.proof`, proved or still `sorry`.

**Decisions already taken:**
- The statements were frozen as they stand after M174 REVIEW's edits 1-3 (applied with the user's go, 9 Dec): the
  lemma without the rows (A1), clause F on the valuation ring O, not its completion (A2), the shift for D only (A3).
- Never edit a frozen file. If a statement looks false as frozen, report it at once (`URGENT:`, these are careful
  statements) with the statement you propose; prove the rest.
- Kernel only: nothing from `lean/README.md`, Forbidden (no `native_decide`, `decide +native`, `Lean.ofReduceBool`).
- General lemmas (valuations, places, Laurent and Puiseux series, derivations) go to new files under `QS/Lib/`,
  public, with names that say what they are: the curve and surface lanes will reuse them.
- Memory is not a design constraint: small changes that lower a check's memory are welcome; never make a proof
  significantly longer or more complicated only to fit your share; if a check needs more, say so (`MEMORY:` below).
- Running beside you, each in its own worktree: X103 (track H), X106 (the stored certificates as Lean data), X108
  (soundness of kinds 10 and 11, which rests on `PlaceTwisted` through its `X.proof`). None of you writes another's
  files.

**Small proofs:** the proofs are the task, the witnesses included.

**Setup:** cores 4-7, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X109` (branch X109), time limit 4 h
from the start your log gives. If 3 GB is not enough for a check you need, say so at once in your status line
(`STATUS HH:MM | MEMORY: <which check, how much> | ...`) and in `result.md`; never weaken a statement or skip a check
to fit.
