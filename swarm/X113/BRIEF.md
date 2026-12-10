# Lean proof lane X113: the regular leaves (R20, K4b)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements** (all frozen 9 Dec, light, `swarm/X98/REVIEW.md`; each proof file in `QS/Proofs/` is `sorry` now; the
register's `source` column gives each one's source): `RegularSlope`, `RegularBoundedCentre`, `RegularSubwall`,
`RegularWallMoving`. They are four of the hypotheses of the frozen `NoSurfaceOfLeaves`, so they lie on `QS.N`'s path
through `NoSurface` and `TCore`.

**The natural-language proof:** `swarm/M176/K4_sheet.md` §§2.4-2.6; `swarm/X78/logarithmic_unbounded.md` (lines
7-37), `swarm/X78/regular_center.md`, `swarm/M154/subwall.md` with `swarm/M154/REVIEW.md` §2 item 1,
`swarm/X83/wall.md`; `swarm/X98/REVIEW.md` §§2-3 and §8. You may use every frozen statement through its `X.proof`,
proved or still `sorry`. Now proved and merged: the place lemma (`Place*`, X109; general lemmas in `QS/Lib/`, e.g.
`RamifiedDerivation`, `IntegralDerivationTaylor`, `RationalCoordinatePlace`) and the checkers of kinds 7, 8, 10, 11
(`Cert*Sound`, X104, X108).

**Decisions already taken:**
- A step that rests on a stored certificate becomes a named `sorry` lemma (exact statement, smaller than its target)
  until the stored certificates are merged (X106, D1, on its branch, under review); name in result.md which
  certificate each such lemma needs.
- Never edit a frozen file. If a statement is false as frozen, or needs a hypothesis its consumer cannot supply,
  report it (`URGENT:`) with the statement you propose; prove the rest.
- Kernel only: nothing from `lean/README.md`, Forbidden. `letI` inside a proof is allowed as the README says.
- General lemmas go to new files under `QS/Lib/`, public, with names that say what they are; reuse what is there.
- Running beside you, each in its own worktree: X103 (track H), X111 (the surface leaves and `NoSurface`; it may
  use your four statements through `.proof`), X112 (the threefolds). None of you writes another's files.

**Small proofs:** the proof is the task.

**Setup:** cores 4-7, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X113` (branch X113), time limit 3 h
from the start your log gives. Memory is not a design constraint (`lean/README.md`): if a check needs more, say so
in your status line (`STATUS HH:MM | MEMORY: <which check, how much> | ...`).
