# Lean proof lane X112: the threefolds (R20, K3)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements** (all frozen 9 Dec, light, `swarm/X95/REVIEW.md`; each proof file in `QS/Proofs/` is `sorry` now; the
register's `source` column gives each one's source):
- On `QS.N`'s path through `TCore` (X110 proved `TCore` from its parts), first: `ThreefoldDimension`,
  `ThreefoldDominance`.
- Then: `VelocityBoundary`, `RadialDepths`, `CollisionFirstLayer`, `CollisionBoundaryOrders`.

**The natural-language proof:** the sources in the register rows (X88 `proof.md` §§4-5; M160 `result.md` §3 and
REVIEW; M148 §§1-4; M159, M162 and M165 REVIEWs; M162 `q.md` §6; M165 `n0.tex` Lemmas 4 and 12;
`statements/N_proof_nodes.md` §4). `swarm/X95/REVIEW.md` "Other lanes and the graph": the second conjunct of
`ThreefoldDimension` follows from the first and `NineRowsGenericFibre` (no Hilbert polynomials), and a bridge lemma
`universalRow (nineIndex i)` at k = `chargedRow k i`. You may use every frozen statement through its `X.proof`,
proved or still `sorry` (in particular `NineRowsGenericFibre`, M163's row identities, the certificate checkers).

**Decisions already taken:**
- X95's three ambiguities as frozen: the 23/21 degree bound stays; the guard h_F ≠ 0 everywhere; `CollisionFirstLayer`
  through depth 9.
- A step that rests on a stored certificate becomes a named `sorry` lemma (exact statement, in `QS/Proofs/` or
  `QS/Lib/`, smaller than its target), until the stored certificates are merged: X106 (D1) produced them as
  `QS/Data/` and acceptance theorems on its branch; they are not on swarm yet. Name in result.md which certificate each
  such lemma needs.
- Never edit a frozen file. If a statement is false as frozen, or needs a hypothesis its consumer cannot supply,
  report it (`URGENT:`) with the statement you propose; prove the rest.
- Kernel only: nothing from `lean/README.md`, Forbidden.
- General lemmas (transcendence degree, D-stable primes, rows) go to new files under `QS/Lib/`, public, with names
  that say what they are; reuse what is there.
- Running beside you, each in its own worktree: X103 (track H), X111 (the surface case, `NoSurface`). None of you
  writes another's files.

**Small proofs:** the proof is the task.

**Setup:** cores 12-15, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X112` (branch X112), time limit 4 h
from the start your log gives. Memory is not a design constraint (`lean/README.md`): if a check needs more, say so
in your status line (`STATUS HH:MM | MEMORY: <which check, how much> | ...`).
