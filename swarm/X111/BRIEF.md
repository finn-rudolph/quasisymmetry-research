# Lean proof lane X111: the surface case, up to `QS.NoSurface` (R20, K4a)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements** (all frozen 9 Dec, `swarm/X98/REVIEW.md`; each proof file in `QS/Proofs/` is `sorry` now; the
register's `source` column gives each one's source):
- `PlaceShiftTX` (light), `PlaceLeaf` (careful), `NoTransversalTX` (light), `NoLogPoleTX` (light),
  `OneSlopeSurface` (light), `NoSurfaceAlgCentre` (light), `GermTypeIIFirst` (light): the leaves.
- `NoSurfaceOfLeaves` (light): the (P3) case split from the leaves.
- `NoSurface` (light): then `NoSurfaceOfLeaves.proof` applied to its inputs' `.proof` terms.
Order is yours; `NoSurfaceOfLeaves` and `NoSurface` first is fine if the leaves take long.

**The natural-language proof:** `swarm/M176/K4_sheet.md` (§2: 2.1, 2.3, 2.7-2.10), `swarm/M176/b400eeac_place.md`
(Lemmas T, L, A, I), `swarm/M176/REVIEW.md` §2, `swarm/X84/slope_projection.md`, `swarm/X84/algebraic_centre.md`,
`swarm/X73/one_slope.md` (first half), `statements/N_proof_nodes.md` §5 (P3). `swarm/X98/REVIEW.md` §§1-3 and §8
(what a proof needs: `PlaceLeaf` is the Taylor-map construction, no completion; `NoSurfaceOfLeaves` needs a generic
place, Mathlib `LocalSubring.exists_le_valuationSubring`, plus discreteness on a finite extension). You may use every
frozen statement through its `X.proof`, proved or still `sorry`: in particular the place lemma (`Place*`, X109 is
proving them now), `GermCellII` (open research, M176-a), `TConstCurv` and the regular-leaf statements
(`Regular*`, a later lane).

**Decisions already taken:**
- X98's ambiguity 3 is settled in `lean/README.md` (Forbidden): `letI` inside a proof in `QS/Proofs/` or `QS/Lib/`
  is allowed for a structure Mathlib does not provide, e.g. the ℂ-algebra on `AlgebraicClosure (ResField ν)`.
- Never edit a frozen file. If a statement is false as frozen, or needs a hypothesis its consumer cannot supply,
  report it (`URGENT:`) with the statement you propose; prove the rest.
- Kernel only: nothing from `lean/README.md`, Forbidden.
- General lemmas (places, valuations, Laurent series, transcendence degree) go to new files under `QS/Lib/`, public,
  with names that say what they are. Reuse what is there (`QS/Lib/LaurentDerivative.lean`, X108's `QS/Lib/Cert*`,
  X109's place files once merged).
- Running beside you, each in its own worktree: X103 (track H), X106 (stored certificates as Lean data), X109 (the
  place lemma). None of you writes another's files.

**Small proofs:** the proof is the task.

**Setup:** cores 0-3, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X111` (branch X111), time limit 4 h
from the start your log gives. Memory is not a design constraint (`lean/README.md`): if a check needs more, say so
in your status line (`STATUS HH:MM | MEMORY: <which check, how much> | ...`).
