# Lean proof lane X129: the logarithmic pole (R20, K4a continued)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statement:** the frozen `NoLogPoleTX` (light, `swarm/X98/REVIEW.md`) rests on one named `sorry` lemma,
`logPole_normalized_rows` (`QS/Proofs/NoLogPoleTX.lean`), left by X127. Your task is to prove it. What X127 did, the
hypothesis it added to `scaledLogPole_rows` and why, and the bounded chart it built: `swarm/X127/result.md` ("Logarithmic
pole", "Ideas not pursued") and `swarm/X127/NOTES.md`. Earlier: `swarm/X111/result.md`, `swarm/X111/REVIEW.md` §§2-3,
`swarm/X121/result.md`.

**The natural-language proof:** `swarm/X127/log_pole.md`, with its exact computation `swarm/X127/log_pole.py` and
transcript `swarm/X127/log_pole.txt` (not yet independently reviewed); its sources `swarm/X111/REVIEW.md` §3.3 and
`swarm/M176/K4_sheet.md` §2.9 (X84 `slope_projection.md`). You may
use every frozen statement through its `X.proof`, and every merged lemma: X109's place lemma, X111's, X121's and X127's
`QS/Lib/` and proofs (`LogPole.chart_of_pole`, Laurent substitution and ramification), X122's
`QS/Lib/LaurentBoundary.lean` (Laurent lower bounds, Euler jets), the checkers with their proved soundness theorems.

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
- Running beside you, each in its own worktree: X130 (`algebraicCentre_positionPole`, also from branch X127), X123
  (the hierarchy's two lemmas), X124 (the regular leaves' lemmas), X125 (the threefolds' lemmas), X126 (the curves
  without certificates). None of you writes another's files; X130 works in `QS/Proofs/NoSurfaceAlgCentre.lean`.

**Small proofs:** the proof is the task.

**Setup:** cores 0-3 (shared with a referee), memory: your scope's cap of 3 GB, Lean included (the worktree has the
built modules; `swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X129` (branch X129, from
X127), time limit 4 h from the start your log gives.
