# Lean proof lane X131: the pole cells of a curve, through germs (R20, K2b part two)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statement:** the frozen `CurvePoleCells` (`lean/QS/Statements/CurvePoleCells.lean`; its proof file
`lean/QS/Proofs/CurvePoleCells.lean` is `sorry`). `TCurveOfLeaves` (proved by X126) takes it as a hypothesis, so
`TCurve`, `TStar4` and `QS.N` rest on it. Your task is to prove it.

**The natural-language proof:** X128's written proof of the germ form `QS.GermPoleCells`, ACCEPTED by its referee:
`swarm/X128/result.md`, with its certificates, rows and checker (`swarm/X128/cert_*.json`, `rows_*.json`, `check.py`,
`check.txt`), and `swarm/X128/REVIEW.md` (§8: what a Lean lane needs, item by item; the corrections in §§3-5). The germ
form and the bridge `curvePoleCells_of_germ : GermPoleCells → CurvePoleCells` are stated and compiled in
`swarm/X128/brief/germ_bridge.lean` (standard axioms only). The method and its Lean form are X116's (`swarm/X116/`)
and X122's (`lean/QS/Proofs/GermCell*.lean`, `lean/QS/Lib/LaurentBoundary.lean`), for `GermCellII`. You may use every
frozen statement through its `X.proof`, and every merged lemma: `GermCellII.of_field`, `QS.PlaceTwisted`,
`PlaceInduced`, `PlaceCurve`, the place-clearing data (`QS/Data/CertPlaceClearing.lean`, `lean/gen/cert_place.py`,
`CertTwistClearSound`), the checkers with their proved soundness theorems.

**Order:** your choice; the referee names the jet link (the frozen rows 1 and 2 equal the jet rows R₁, R₂ at the true
jets, to order 5) as the main risk. Say your order and why in NOTES.md.

**Decisions already taken:**
- The germ form may be an internal theorem of `QS/Proofs/` or a new statement with a register row; the target is the
  frozen `CurvePoleCells` exactly as frozen. Never edit a frozen file; if a statement is false as frozen, report it
  (`URGENT:`). A step you cannot close stays a named `sorry` lemma with its exact statement and source, for a proof
  referee.
- Kernel only: nothing from `lean/README.md`, Forbidden. Data comes from a generator in `lean/gen/` recording the
  source sha256, into `QS/Data/` with register rows; lint it for the hash pitfall. A checked identity must not hold for
  any data.
- A check that needs more than your share runs on the cluster: write `MEMORY: CLUSTER CHECK <commit>` with the module
  names in your status line. Memory is not a design constraint (`lean/README.md`).
- Running beside you, each in its own worktree: X124 (the regular leaves' lemmas), X125 (the threefolds' lemmas),
  X129 (`logPole_normalized_rows`), X130 (`algebraicCentre_positionPole`). None of you writes another's files.

**Small proofs:** the proof is the task.

**Setup:** cores 16-19 (shared with the orchestrator's short runs), memory: your scope's cap of 6 GB, Lean included
(the worktree has the built modules; `swarm/sw lean` sets Lean's threads from your share), worktree
`~/Code/mhd_wt/X131` (branch X131), time limit 4 h from the start your log gives.
