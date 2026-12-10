# Lean proof lane X120: soundness of the checkers for kinds 9 and 13 (R20, S2's proof lane)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements** (frozen 10 Dec, light, brief X114, review `swarm/X114/REVIEW.md`; their proof files in
`lean/QS/Proofs/` are `sorry` now; English text `lean/statements/CertBranchRankIrred.md`):
- `QS.CertBranchRankSound`, `QS/Statements/CertBranchRankSound.lean` (kind 9, M165's branch-points lemma C5).
- `QS.CertLowDegreeIrredSound`, `QS/Statements/CertLowDegreeIrredSound.lean` (kind 13, M148 Proposition 3, C4).

The checkers they are about (X114, frozen): `QS/Defs/CertBranchRank.lean`, `CertBranchJetAlgebra.lean`,
`CertLowDegreeIrred.lean`.

**The natural-language proof:** none written as a proof. X114 says what each checker verifies and where the
boundary of each statement lies: `swarm/X114/result.md` (kinds 9 and 13, "Boundary of the result"); its referee:
`swarm/X114/REVIEW.md`, with the three readings the user accepted at the freeze (C5's "8 rows" are eight generators;
C5 at δ = 1, the dilation is part of the separate tie; soundness speaks of the stored jets, the tie to the frozen rows
is a separate step). The sources: `swarm/M165/` (n0.tex, C5), `swarm/M160/` (branch9.py), M148 Proposition 3. The
models: X108's proofs for kinds 10 and 11 (`swarm/X108/result.md`), X104's for kinds 7 and 8, X94's
(`QS/Proofs/CertBranchSound.lean`, `QS/Lib/CertBranch*.lean`) and M169's (`QS/Lib/CertSum.lean`, `CertDeriv.lean`,
`CertTable.lean`). You may use every frozen statement through its `X.proof`, and the public lemmas there.

**Decisions already taken:**
- The statements and the checkers are frozen. If a statement is false as frozen, or a checker accepts something
  unsound, stop that part and report it at once in your status line (`URGENT:`), with a counterexample and the edit
  you propose; prove the rest.
- Kernel only: nothing from `lean/README.md`, Forbidden. Mathlib tactics in the proofs are fine.
- New lemmas go to new files under `QS/Lib/` (e.g. `CertBranchRank*.lean`, `CertLowDegree*.lean`).
- Memory is not a design constraint (`lean/README.md`). A check that needs more than about 8 GB runs on the cluster:
  write `MEMORY: CLUSTER CHECK <commit>` with the module names in your status line.
- Running beside you, each in its own worktree: X117 (the regular leaves' lemmas), X118 (the stored certificates),
  X119 (Q = 0), and X112's proof referee (an Opus agent, on your cores). None of you writes another's files.

**Small proofs:** the proofs are the task.

**Setup:** cores 12-15, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X120` (branch X120), time limit 3 h
from the start your log gives.
