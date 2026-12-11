# Lean proof lane X130: the algebraic centre (R20, K4a continued)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statement:** the frozen `NoSurfaceAlgCentre` (light, `swarm/X98/REVIEW.md`) rests on one named `sorry` lemma,
`algebraicCentre_positionPole` (`QS/Proofs/NoSurfaceAlgCentre.lean`), left by X111; X121 and X127 did not reach it.
Your task is to prove it. What it says and needs: `swarm/X111/result.md`; the proof referee's verdict (exact, plausibly
true), the work it needs and its hypotheses' supply: `swarm/X111/REVIEW.md` §§2, 3.2; the routes suggested since:
`swarm/X121/result.md` ("Ideas left for the next lane") and `swarm/X127/result.md` ("Ideas not pursued").

**The natural-language proof:** the sources X111's result and REVIEW name for it (`swarm/M176/K4_sheet.md` §§2.7, 3
among them). You may use every frozen statement through its `X.proof`, and every merged lemma: X109's place lemma,
X111's, X121's and X127's `QS/Lib/` and proofs, X122's `QS/Lib/LaurentBoundary.lean` (Laurent lower bounds, Euler
jets), the checkers with their proved soundness theorems, `EightRowsAreFour` (proved; X111 REVIEW §2 says this lemma
needs it).

**Decisions already taken:**
- You continue branch X127 (not yet merged; its proof referee is running, and its findings come to your INBOX).
- The named lemmas are not frozen: you may restate one (smaller, exact) or split it, and say so in result.md. Never
  edit a frozen file; if a statement is false as frozen, report it (`URGENT:`). A step you cannot close stays a named
  `sorry` lemma with its exact statement and source, for a proof referee.
- Kernel only: nothing from `lean/README.md`, Forbidden. Data comes from a generator in `lean/gen/` recording the
  source sha256, into `QS/Data/` with register rows; lint it for the hash pitfall. A checked identity must not hold for
  any data.
- A check that needs more than about 8 GB runs on the cluster: write `MEMORY: CLUSTER CHECK <commit>` with the
  module names in your status line. Memory is not a design constraint (`lean/README.md`).
- Running beside you, each in its own worktree: X129 (`logPole_normalized_rows`, also from branch X127), X123 (the
  hierarchy's two lemmas), X124 (the regular leaves' lemmas), X125 (the threefolds' lemmas), X126 (the curves without
  certificates). None of you writes another's files; X129 works in `QS/Proofs/NoLogPoleTX.lean`.

**Small proofs:** the proof is the task.

**Setup:** cores 12-15 (shared with X123, whose heavy checks run on the cluster), memory: your scope's cap of 3 GB,
Lean included (the worktree has the built modules; `swarm/sw lean` sets Lean's threads from your share), worktree
`~/Code/mhd_wt/X130` (branch X130, from X127), time limit 4 h from the start your log gives.
