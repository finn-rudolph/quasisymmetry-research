# Lean proof lane X138: N = 0: the nine rows at the generic fibre (R20)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statement:** the frozen `NineRowsGenericFibre` (`lean/QS/Statements/NineRowsGenericFibre.lean`, graph
[fa81b4a3]; its proof file `lean/QS/Proofs/NineRowsGenericFibre.lean` is `sorry`). `ThreefoldDimension`, `TCore`,
`TStar4` and `QS.N` rest on it, with `CurveNoPoleI`-`III` and `no_threefold_over_position_surface`: the last five
gaps of `QS.N`. Your task is to prove it.

**The natural-language proof:** M165's `swarm/M165/n0.tex`, Theorem 1 and its steps C1-C8 (`swarm/M165/result.md`,
`verify.py`, `verify.txt`, `REVIEW.md`), and M160 §1 (`swarm/M160/result.md`). The statement review:
`swarm/X95/REVIEW.md` ("Other lanes and the graph": the bridge lemma between `universalRow (nineIndex i)` and
`chargedRow k i`, and how part 1 gives part 2). The D1 families: `NZero*` (C1 rows, C2 lifts and corrections, C3
minors with their tie to the stored rows, C7 axis, C8 resultant 123, the two vertex statements) and `CertDetC6`
(C6). What D1 left for this proof (`swarm/X118/REVIEW.md`, "For other lanes", [fa81b4a3]; `swarm/X106/REVIEW.md`):
the `Macaulay.rows` meaning lemma, the scaling from the dl = 1 slice to every dl with dl·h_F ≠ 0 (X106 ambiguity 5),
and E1b. X106's table: C4's witnesses are not stored, C5 (kind 9) has no format, C8's order scans have none; form 8a
alone does not certify the rank of M160's Macaulay matrices (`swarm/M177/REVIEW.md`, ambiguity 1).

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
- Running beside you, each in its own worktree: X135 (`CurveNoPoleI`), X136 (`CurveNoPoleII`), X137
  (`CurveNoPoleIII`). None of you writes another's files. Name your new files `QS/Proofs/NineRowsGenericFibre*.lean`
  or `QS/Lib/NineRowsGenericFibre*.lean` and put new declarations in the namespace `QS.NineRowsGenericFibreProof`: two
  lanes' equal names broke merges before.
- E1b (the C1 derivative rows of orders 1 and 2 tied to the frozen field, `swarm/X106/REVIEW.md`, "Optional E1b"):
  do it before your proof uses those rows (the referee's recommendation (b), accepted by the user 10 Dec).
- First, in `NOTES.md`: your plan, the chain from the acceptances and soundness theorems to the frozen statement,
  naming the acceptances you use and any step no certificate covers. Then prove.

**Small proofs:** the proof is the task.

**Setup:** cores 12-15 (Lean's threads follow your share through `swarm/sw lean`), memory 3 GB, Lean included
(importing a whole certificate family takes about 2.5 GB), worktree `~/Code/mhd_wt/X138` (branch X138, from swarm
651af31), time limit 4 h from the start your log gives.
