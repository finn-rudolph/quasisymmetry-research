# Lean proof lane X133: the moving wall (R20, K4b continued)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statement:** the frozen `RegularWallMoving` rests on two named `sorry` lemmas in `QS/Proofs/RegularWallMoving.lean`,
left by X113 and unchanged since: `moving_amplitude_eliminants` and `wall_normal_rows`. Your task is to prove them.
What each says and needs, and where its hypotheses come from: the proof referees' verdicts in `swarm/X113/REVIEW.md`
§3 ("RegularWallMoving", "Grouped by kind of work") and `swarm/X117/REVIEW.md` §§3.3-3.4; the remaining step of each:
`swarm/X124/result.md` ("Other open named lemmas").

**The natural-language proof:** X83 `wall.md` and its transcripts (`F_Q`, `G_Q`, `constant_Q`, `exceptional`,
`normal`), as X113's REVIEW names them. You may use every frozen statement through its `X.proof`, and every merged
lemma: X124's raw-row dictionary (`Frenet.raw_row`, `Frenet.raw_field`, `Frenet.letters_eq`) and Laurent layers,
X111's specialization lemma (coprimality at a specialization; X117 REVIEW §3.4 suggests it for the coprimality over
ℚ(b)), X113's and X117's `QS/Lib/`, X122's `QS/Lib/LaurentBoundary.lean`, the checkers with their proved soundness
theorems, `EightRowsAreFour`.

**Order:** your choice; say why in NOTES.md.

**Decisions already taken:**
- The named lemmas are not frozen: you may restate one (smaller, exact) or split it, and say so in result.md. Never
  edit a frozen file; if a statement is false as frozen, report it (`URGENT:`). A step you cannot close stays a named
  `sorry` lemma with its exact statement and source, for a proof referee.
- Kernel only: nothing from `lean/README.md`, Forbidden. Data comes from a generator in `lean/gen/` recording the
  source sha256, into `QS/Data/` with register rows; lint it for the hash pitfall. A checked identity must not hold for
  any data.
- A check that needs more than your share runs on the cluster: write `MEMORY: CLUSTER CHECK <commit>` with the module
  names in your status line. Memory is not a design constraint (`lean/README.md`).
- Running beside you, each in its own worktree: X132 (`RegularBoundedCentre`'s six lemmas), X125 (the threefolds'
  lemmas), X129 (`logPole_normalized_rows`), X130 (`algebraicCentre_positionPole`), X131 (`CurvePoleCells`). None of
  you writes another's files.

**Small proofs:** the proof is the task.

**Setup:** cores 12-15 (shared with X130), memory: your scope's cap of 3 GB, Lean included (the worktree has the built
modules; `swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X133` (branch X133), time limit
4 h from the start your log gives.
