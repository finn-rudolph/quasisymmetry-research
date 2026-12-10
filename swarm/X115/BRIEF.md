# Lean proof lane X115: Theorem A, `CertA2`-`CertA4` and `EightRowsAreFour` (R20, CA)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements** (all frozen 9 Dec, light, `swarm/X97/REVIEW.md`; each proof file in `QS/Proofs/` is `sorry` now):
`CertA2`, `CertA3`, `CertA4` (the identities for R₅, R₆, R₇ of M163's Theorem A) and `EightRowsAreFour` (the ideal
equality and the eight-row consequence for the frozen J). `EightRowsAreFour` is on `QS.N`'s path: the frozen
`RegularSubwall` and `RegularWallMoving` use it (X113), and X111's `algebraicCentre_positionPole` will.

**The natural-language proof:** `swarm/M163/lane/result.md` §§1, 3.1 (Theorem A); `swarm/X97/REVIEW.md`, "For the
proof lane and other lanes" (bridges, coefficient tables, cost) and the ambiguities as frozen (all k; the algebraic
form of consequence 2; X95's coefficient tables). The model is the proved `QS.CertA1` (`QS/Proofs/CertA1.lean`,
`QS/Data/CertA1Rows.lean`, `swarm/M169/`, `swarm/M173/`). You may use every frozen statement through its `X.proof`.

**Order:** pilot first. Time `checkDeriv` on one DR₁ block at row size (X97: neither M169 nor M173 measured it) and
write the timing and memory in your status line and NOTES before planning the chunks. Then `CertA2`-`CertA4`, then
`EightRowsAreFour` from them and `CertA1`.

**Decisions already taken:**
- Never edit a frozen file. If a statement is false as frozen, report it (`URGENT:`); prove the rest.
- Kernel only: nothing from `lean/README.md`, Forbidden (no `native_decide`, `decide +native`). Data comes from a
  generator in `lean/gen/` that records the source sha256, never typed; lint it for the hash pitfall (`lean/README.md`,
  Data). A checked identity must not hold for any data (an empty product, or the same polynomial with opposite signs).
- A check that needs more than your share: say so (`MEMORY:` in your status line); one that needs more than about
  8 GB runs on the cluster (write `MEMORY: CLUSTER CHECK <commit>` with the module names). Do not split a proof into
  many more pieces only to fit memory (`lean/README.md`).
- General lemmas go to new files under `QS/Lib/`, public. Running beside you, each in its own worktree: X112 (the
  threefolds), X114 (certificate formats). None of you writes another's files.

**Small proofs:** the proof is the task.

**Setup:** cores 0-3, memory: your scope's cap of 4 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X115` (branch X115), time limit 3 h
from the start your log gives.
