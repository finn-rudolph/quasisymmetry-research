# Lean proof lane X135: no pole of type (i) on a curve, alternative 1 (R20, K2b part two)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statement:** the frozen `CurveNoPoleI` (`lean/QS/Statements/CurveNoPoleI.lean`; its proof file
`lean/QS/Proofs/CurveNoPoleI.lean` is `sorry`). `TCurveOfLeaves` (proved) takes it as a hypothesis, so `TCurve`,
`TStar4` and `QS.N` rest on it, with `CurveNoPoleII`, `CurveNoPoleIII`, `NineRowsGenericFibre` and
`no_threefold_over_position_surface`: the last five gaps of `QS.N`. Your task is to prove it.

**The natural-language proof:** the register row's sources: `swarm/X75/result.md` (table, row 1), `swarm/X75/alt1.md`
(with `alt1_rone.md`, `alt1_half.md`, `alt1_zero.md` and their checks), the certificates
`swarm/M155/cert/alt1_*.json` (`case_split` and `chart` give the hypotheses; `swarm/M155/result.md`,
`FORMAT_M155.md`, `REVIEW.md` verdict 4), and M163's Theorem A for the four rows (`EightRowsAreFour`, `CertA1`-`A4`:
proved). The statement review: `swarm/M174/REVIEW.md` §4 and §8. The D1 families for alternative 1:
`M155Alt1R1Finite*`, `M155Alt1R2Finite*`, `M155Alt1R2SqrtFinite*`, `M155Alt1R43SqrtFinite*`, `M155Elim*`,
`M155Clearing*`; X106's table says M155's `first_exponent` tests have no format. The model for turning valuation
conditions at a place into series and certificates: X131's proof of `CurvePoleCells` (`lean/QS/Proofs/GermPole*.lean`,
`CurvePoleCells.lean`; `swarm/X131/result.md`; `swarm/X128/REVIEW.md` §8), with the proved place lemmas
(`QS.PlaceCurve`, `PlaceTwisted`, `PlaceInduced` and the others).

**Decisions already taken:**
- The target is the frozen statement exactly as frozen. Never edit a frozen file (a row with a sha256 in
  `lean/STATEMENTS.md`); if a statement is false as frozen, report it (`URGENT:`). A step you cannot close stays a
  named `sorry` lemma with its exact statement and its source, for a proof referee.
- The certificates are in Lean (D1: X106, X118, X134; merged 11 Dec). Their acceptance statements
  `lean/QS/Statements/<family>*Accept.lean` are frozen (10 Dec, the user's go) and proved: use them through their
  `.proof`. What each one says: its docstring and register row, `swarm/X118/result.md`, `swarm/X106/result.md`,
  `swarm/X134/kernel_status.tsv`; the reviews `swarm/X106/REVIEW.md`, `swarm/X118/REVIEW.md`. What an accepted
  certificate means: the soundness theorems `QS/Statements/Cert*Sound.lean` (all proved). Which family serves which
  statement, and which needs have no Lean format yet: `swarm/X106/NOTES.md`, the table at the top.
- The acceptance proofs were built on the cluster (some take up to 16 GB) and are in your worktree's build. Build
  only your own targets. Never edit an existing file under `QS/Lib/`, `QS/Data/` or `QS/Defs/`: lake would then
  rebuild those proofs. If lake starts rebuilding an `...Accept` proof, stop it and say so in your status line.
- Kernel only: nothing from `lean/README.md`, Forbidden. New data comes from a generator in `lean/gen/` that records
  its sources' sha256, into `QS/Data/` with register rows; lint it for the hash pitfall. A checked identity must not
  hold for any data.
- A check that needs more than your share runs on the cluster: write `MEMORY: CLUSTER CHECK <commit>` with the
  module names in your status line. Memory is not a design constraint (`lean/README.md`).
- Running beside you, each in its own worktree: X136 (`CurveNoPoleII`), X137 (`CurveNoPoleIII`), X138
  (`NineRowsGenericFibre`). None of you writes another's files. Name your new files `QS/Proofs/CurveNoPoleI*.lean` or
  `QS/Lib/CurveNoPoleI*.lean` and put new declarations in the namespace `QS.CurveNoPoleIProof`: two lanes' equal names
  broke merges before.
- First, in `NOTES.md`: your plan, the chain from the acceptances and soundness theorems to the frozen statement,
  naming the acceptances you use and any step no certificate covers. Then prove.

**Small proofs:** the proof is the task.

**Setup:** cores 0-3 (Lean's threads follow your share through `swarm/sw lean`), memory 3 GB, Lean included
(importing a whole certificate family takes about 2.5 GB), worktree `~/Code/mhd_wt/X135` (branch X135, from swarm
651af31), time limit 4 h from the start your log gives.
