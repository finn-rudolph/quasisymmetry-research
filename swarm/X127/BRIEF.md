# Lean proof lane X127: the surfaces' last three lemmas (R20, K4a continued)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements:** the frozen `NoLogPoleTX`, `GermTypeIIFirst`, `NoSurfaceAlgCentre` (light, `swarm/X98/REVIEW.md`) each rest
on one named `sorry` lemma left by X111 and X121 (both merged): `scaledLogPole_rows` (`QS/Proofs/NoLogPoleTX.lean`),
`typeII_canonical_chart` (`QS/Proofs/GermTypeIIFirst.lean`), `algebraicCentre_positionPole`
(`QS/Proofs/NoSurfaceAlgCentre.lean`). Your task is to prove them. What each says and needs: `swarm/X111/result.md`;
the proof referee's verdicts (all exact, plausibly true, smaller), the work each needs and its hypotheses' supply:
`swarm/X111/REVIEW.md` §§2-3; what X121 found and the routes it suggests: `swarm/X121/result.md` (the table and "Ideas
left for the next lane").

**The natural-language proof:** the sources each lemma names in X111's result and REVIEW (`swarm/M176/K4_sheet.md`
§§2.7, 3 among them). You may use every frozen statement through its `X.proof`, and every merged lemma: X109's place
lemma, X111's and X121's `QS/Lib/` and proofs (the stationary specialization, the canonical W12 coefficients), X122's
`QS/Lib/LaurentBoundary.lean` (Laurent lower bounds, Euler jets), the checkers with their proved soundness theorems,
`EightRowsAreFour` (proved; `algebraicCentre_positionPole` needs it, X111 REVIEW §2).

**Order:** your choice, cheapest first by your own estimate; say why in NOTES.md.

**Decisions already taken:**
- The named lemmas are not frozen: you may restate one (smaller, exact) or split it, and say so in result.md. Never
  edit a frozen file; if a statement is false as frozen, report it (`URGENT:`). A step you cannot close stays a named
  `sorry` lemma with its exact statement and source, for a proof referee.
- Kernel only: nothing from `lean/README.md`, Forbidden. Data comes from a generator in `lean/gen/` recording the
  source sha256, into `QS/Data/` with register rows; lint it for the hash pitfall. A checked identity must not hold for
  any data.
- A check that needs more than about 8 GB runs on the cluster: write `MEMORY: CLUSTER CHECK <commit>` with the
  module names in your status line. Memory is not a design constraint (`lean/README.md`).
- Running beside you, each in its own worktree: X123 (the hierarchy's two lemmas), X124 (the regular leaves' twelve
  lemmas), X125 (the threefolds' lemmas), X126 (the curves without certificates). None of you writes another's files.

**Small proofs:** the proof is the task.

**Setup:** cores 0-3, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X127` (branch X127), time limit 4 h
from the start your log gives.
