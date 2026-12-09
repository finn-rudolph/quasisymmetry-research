# Lean proof lane X94: soundness of the branch certificate checker

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements:** prove `QS.CertBranchSound`, `lean/QS/Statements/CertBranchSound.lean`, frozen (light review,
`swarm/X93/REVIEW.md`); its proof file `lean/QS/Proofs/CertBranchSound.lean` is `sorry` now. English text:
`lean/statements/CertBranchSound.md`. The checker it is about: `lean/QS/Defs/CertBranch.lean`,
`lean/QS/Defs/CertBranchPoly.lean` (frozen), built on M169's frozen format `lean/QS/Defs/CertPoly.lean`,
`CertCheck.lean`.

**The natural-language proof:** none written as a proof. X93 wrote the checker and says why each step should be sound
and which steps are delicate: `swarm/X93/result.md` (Representation; Handoff to the proof lane). The light review
`swarm/X93/REVIEW.md` sketches a proof step by step (induction over the tree with the field inside the motive; the
scope invariant; `normalize` through the algebraic closure). The Python original and its step semantics: `swarm/M152/FORMAT.md`, `swarm/M155/FORMAT_M155.md`.
The model for the proofs: M169's soundness proofs of its own checkers, `lean/QS/Lib/Cert*.lean` and
`lean/QS/Proofs/CertSumSound.lean`, `CertDerivSound.lean`, `CertTableSound.lean`; you may use their frozen
statements and the lemmas there (e.g. `checkSum_sound`, `eval_mulP`, `eval_addP`, `eval_sumAll` in `lean/QS/Lib/CertSum.lean`).

**Decisions already taken:**
- The statement and the checker are frozen: never edit `QS/Defs/CertBranch*.lean` or the statement file. If the
  statement is false as frozen, or a step of the checker accepts something unsound, stop that part and report it at
  once in your status line (`URGENT:`), with a counterexample and the edit you propose; prove the rest.
- Kernel only: no `native_decide`, `decide +native`, `Lean.ofReduceBool` (`lean/README.md`, Forbidden). Mathlib
  tactics in the proofs are fine.
- New lemmas go to new files under `lean/QS/Lib/` (e.g. `CertBranch*.lean`), with rows `draft X94` in
  `lean/STATEMENTS.md` only if you add statements other lanes should cite.
- This lane also measures how fast the proof goes: note in `NOTES.md` the time each part of the proof was done.

**Small proofs:** the whole proof is the task.

**Setup:** cores 0-3, memory 5 GB (`SW_MEM_GB=5 swarm/sw lean X94 …`), worktree `~/Code/mhd_wt/X94` (branch X94),
time limit 4 h from the start your log gives. If 5 GB is not enough, say so at once in your status line
(`MEMORY: …`) and in result.md.
