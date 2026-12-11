# Lean proof lane X132: the bounded centre (R20, K4b continued)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statement:** the frozen `RegularBoundedCentre` rests on six named `sorry` lemmas in
`QS/Proofs/RegularBoundedCentre.lean`, left by X113 and unchanged since: `bounded_leading_profile`,
`bounded_mixed_cubic`, `bounded_trace`, `bounded_transverse`, `flat_radial_order`, `flat_mixed_order`. Your task is to
prove them. What each says and needs: the proof referees' verdicts (exact, true) in `swarm/X113/REVIEW.md` §3
("RegularBoundedCentre", "Grouped by kind of work") and `swarm/X117/REVIEW.md` §§3.3-3.4; the remaining step of each:
`swarm/X124/result.md` ("Other open named lemmas").

**The natural-language proof:** the sources X113's REVIEW names: X78 `regular_center.md`, X75
`regular_position_prime.md` (the "S varies" argument `bounded_leading_profile` needs, X113 REVIEW §3 B), transcript
`regular_check.txt`. You may use every frozen statement through its `X.proof`, and every merged lemma: X124's raw-row
dictionary (`Frenet.raw_row`, `Frenet.raw_field`, `Frenet.letters_eq`) and Laurent layers, X113's and X117's
`QS/Lib/`, X122's `QS/Lib/LaurentBoundary.lean`, the checkers with their proved soundness theorems (kind 10, the
regular exact congruence charts, among them), `EightRowsAreFour`.

**Order:** your choice, cheapest first by your own estimate; say why in NOTES.md.

**Decisions already taken:**
- The named lemmas are not frozen: you may restate one (smaller, exact) or split it, and say so in result.md. Never
  edit a frozen file; if a statement is false as frozen, report it (`URGENT:`). A step you cannot close stays a named
  `sorry` lemma with its exact statement and source, for a proof referee.
- Kernel only: nothing from `lean/README.md`, Forbidden. Data comes from a generator in `lean/gen/` recording the
  source sha256, into `QS/Data/` with register rows; lint it for the hash pitfall. A checked identity must not hold for
  any data.
- A check that needs more than your share runs on the cluster: write `MEMORY: CLUSTER CHECK <commit>` with the module
  names in your status line. Memory is not a design constraint (`lean/README.md`).
- Running beside you, each in its own worktree: X133 (`RegularWallMoving`'s two lemmas), X125 (the threefolds'
  lemmas), X129 (`logPole_normalized_rows`), X130 (`algebraicCentre_positionPole`), X131 (`CurvePoleCells`). None of
  you writes another's files.

**Small proofs:** the proof is the task.

**Setup:** cores 8-11, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X132` (branch X132), time limit 4 h from
the start your log gives.
