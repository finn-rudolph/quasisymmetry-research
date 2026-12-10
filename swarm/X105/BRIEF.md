# Lean statement lane X105: `TCore` from its parts (R20, S1; track K5)

**Rules:** `rules/lean/STATEMENT_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements**, all **light**:
- One composition statement, `<parts> → QS.TCore` (name and file yours; e.g. `QS.TCoreOfParts`), in the style of the
  frozen `QS.TStar4OfParts`, `QS.Level2OfLevels`, `QS.TCurveOfLeaves`: its hypotheses are frozen statements, its
  conclusion the frozen `QS.TCore` (`QS/Statements/TCore.lean`, careful; English text `lean/statements/TCore.md`).
- The parts, all frozen: `QS.ThreefoldDimension`, `QS.ThreefoldDominance`, `QS.NineRowsGenericFibre`,
  `QS.NoSurface` (their rows in `lean/STATEMENTS.md` give the sources). If the argument needs a step that no frozen
  statement gives, state it as a new statement of its own (its own file, its source named) and say so.

**Sources:** `rounds/R19/RESULTS.md` §2, item 1; the K5 sketches in `swarm/X95/REVIEW.md` (Other lanes and the graph, K5) and
`swarm/X98/REVIEW.md` §3 (`TCore → NoSurface` is immediate; `NoSurface` has `TCore`'s binders); (T) at h_F ≠ 0,
graph [a282cf5c] (`swarm/sw facts show a282cf5c`) and `statements/N_proof_nodes.md` §5; `swarm/M163/lane/result.md`
(Theorem A, the rows; Theorem B). The model for a composition statement and its check: `swarm/M171/result.md`
(`NOfInputs` and its proof sketch).

**Decisions already taken:**
- Frozen files (rows with a sha256 in `lean/STATEMENTS.md`) are imported, never edited.
- The review tier: light (`rounds/R20/proof_plan.md`, S1; launched on the user's standing go of 10 Dec).
- Do not prove the statement, not even outside `QS/`. In `result.md`, give a proof sketch of `TCore` from the parts,
  step by step against the sources, and flag any step that needs more than the parts say (a hypothesis a part
  cannot supply is a mismatch to report).
- Running beside you, each in its own worktree: X103 (track H, the expansion behind `Bridge`), X106 (the stored
  certificates as Lean data), X107 (`TopInputs`). None of you writes another's files.

**Small proofs:** none.

**Setup:** cores 0-3, memory: your scope's cap of 2 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X105` (branch X105), time limit 2 h
from the start your log gives. If 2 GB is not enough for a check you need, say so at once in your status line
(`STATUS HH:MM | MEMORY: <which check, how much> | ...`) and in `result.md`; never weaken a statement or skip a check
to fit.
