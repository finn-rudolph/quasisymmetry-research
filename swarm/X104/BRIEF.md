# Lean proof lane X104: soundness of the checkers for kinds 7 and 8 (R20, C78)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements** (all frozen, light, brief M177; their proof files in `lean/QS/Proofs/` are `sorry` now; English text
`lean/statements/CertElimDet.md`, statements 1-4):
- `QS.CertResultantSound`, `QS/Statements/CertResultantSound.lean` (form 7a).
- `QS.CertCoprimeSound`, `QS/Statements/CertCoprimeSound.lean` (form 7b).
- `QS.CertMinorSound`, `QS/Statements/CertMinorSound.lean` (form 8a).
- `QS.CertDetSound`, `QS/Statements/CertDetSound.lean` (form 8b).

The checkers they are about: `QS/Defs/CertModArith.lean`, `CertElim.lean`, `CertMinor.lean` (M177, frozen), on
M169's format `QS/Defs/CertPoly.lean`, `CertCheck.lean`.

**The natural-language proof:** none written as a proof. M177 says why each statement should be true and which step
is delicate: `swarm/M177/result.md` §§2-3; its referee: `swarm/M177/REVIEW.md` (Verdicts, Completeness, Ambiguities).
The models: X94's proof of `QS.CertBranchSound` (`swarm/X94/result.md`, `swarm/X94/NOTES.md`,
`QS/Proofs/CertBranchSound.lean`, `QS/Lib/CertBranch*.lean`) and M169's (`QS/Proofs/CertSumSound.lean`,
`CertDerivSound.lean`, `CertTableSound.lean`, `QS/Lib/CertSum.lean`). You may use every frozen statement through its
`X.proof`, and the public lemmas there.

**Decisions already taken:**
- The statements and the checkers are frozen. If a statement is false as frozen, or a checker accepts something
  unsound, stop that part and report it at once in your status line (`URGENT:`), with a counterexample and the edit
  you propose; prove the rest.
- Form 8a's tie check (`swarm/M177/REVIEW.md`, ambiguity 1) belongs to a later data lane: prove `CertMinorSound` as
  frozen.
- Kernel only: nothing from `lean/README.md`, Forbidden (no `native_decide`, `decide +native`, `Lean.ofReduceBool`).
  Mathlib tactics in the proofs are fine.
- New lemmas go to new files under `QS/Lib/` (e.g. `CertElim*.lean`, `CertMinor*.lean`).
- This lane also measures speed: note in `NOTES.md` the time each statement was proved.
- Running beside you, each in its own worktree: X101 (the compositions on `QS.N`'s tree), X102 and X103 (track H).
  None of you writes another's files.

**Small proofs:** the proofs are the task.

**Setup:** cores 12-15, memory: your scope's cap of 2 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X104` (branch X104), time limit 2 h
from the start your log gives. If 2 GB is not enough for a check you need, say so at once in your status line
(`STATUS HH:MM | MEMORY: <which check, how much> | ...`) and in `result.md`; never weaken a statement or skip a check
to fit.
