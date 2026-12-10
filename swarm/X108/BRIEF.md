# Lean proof lane X108: soundness of the checkers for kinds 10 and 11 (R20, C1011)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements** (all frozen, light, brief X99; their proof files in `lean/QS/Proofs/` are `sorry` now; English text
`lean/statements/CertPlaceSound.md`, statements 1-5):
- `QS.CertCurveCoeffSound`, `QS/Statements/CertCurveCoeffSound.lean`.
- `QS.CertRegularCoeffSound`, `QS/Statements/CertRegularCoeffSound.lean`.
- `QS.CertTwistClearSound`, `QS/Statements/CertTwistClearSound.lean` (rests on `QS.PlaceTwisted`: use it through
  `QS.PlaceTwisted.proof`, still `sorry`).
- `QS.CertWeightedSound`, `QS/Statements/CertWeightedSound.lean`.
- `QS.CertWeightedBlocksSound`, `QS/Statements/CertWeightedBlocksSound.lean`.

The checkers they are about (X99, frozen): `QS/Defs/CertSeries.lean`, `CertPlaceMeaning.lean`, `CertPlacePoly.lean`,
`CertTwisted.lean`, `CertWeighted.lean`, on M169's format `QS/Defs/CertPoly.lean`, `CertCheck.lean`; the places and
gradings they speak of: `QS/Defs/Places.lean`, `TStarGradings.lean`.

**The natural-language proof:** none written as a proof. X99 says why each statement should be true and which step
is delicate: `swarm/X99/result.md` ("Why I expect each to be true, and the delicate step"; "Findings for the proof
and certificate lanes"); its referee: `swarm/X99/REVIEW.md` ("Is each soundness statement plausibly true?",
"Conclusions in the problem's own objects", "For other lanes and the graph"). The clauses behind them:
`swarm/M152/lemma.md`, `swarm/M155/lemma_addendum.md`. The models: X104's proofs for kinds 7 and 8
(`swarm/X104/result.md`, `QS/Lib/CertElim*.lean`, `CertMinor*.lean`, `CertDet*.lean`), X94's
(`QS/Proofs/CertBranchSound.lean`, `QS/Lib/CertBranch*.lean`) and M169's (`QS/Lib/CertSum.lean`, `CertDeriv.lean`,
`CertTable.lean`, `CertChart.lean`). You may use every frozen statement through its `X.proof`, and the public lemmas
there.

**Decisions already taken:**
- The statements and the checkers are frozen. If a statement is false as frozen, or a checker accepts something
  unsound, stop that part and report it at once in your status line (`URGENT:`), with a counterexample and the edit
  you propose; prove the rest.
- Kernel only: nothing from `lean/README.md`, Forbidden (no `native_decide`, `decide +native`, `Lean.ofReduceBool`).
  Mathlib tactics in the proofs are fine.
- New lemmas go to new files under `QS/Lib/` (e.g. `CertSeries*.lean`, `CertWeighted*.lean`).
- Note in `NOTES.md` the time each statement was proved.
- Memory is not a design constraint: small changes that lower a check's memory are welcome; never make a proof
  significantly longer or more complicated only to fit your share; if a check needs more, say so (`MEMORY:` below).
- Running beside you, each in its own worktree: X103 (track H), X106 (the stored certificates as Lean data), X109
  (the place lemma, `PlaceTwisted` among them). None of you writes another's files.

**Small proofs:** the proofs are the task.

**Setup:** cores 0-3, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X108` (branch X108), time limit 3 h
from the start your log gives. If 3 GB is not enough for a check you need, say so at once in your status line
(`STATUS HH:MM | MEMORY: <which check, how much> | ...`) and in `result.md`; never weaken a statement or skip a check
to fit.
