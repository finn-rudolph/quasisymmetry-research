# X105 · Light statement review

Statement: `QS.TCoreOfParts` (`lean/QS/Statements/TCoreOfParts.lean`, lane commit `307f95c`; HEAD `1b10000`).
Sources: `rounds/R19/RESULTS.md` §2 item 1; `swarm/X95/REVIEW.md` (Other lanes, K5) and `swarm/X95/result.md`
("The constant-t case belongs to `TConstCurv`"); `swarm/X98/REVIEW.md` §3; `statements/N_proof_nodes.md` §5, (P1)-(P5);
graph a282cf5c.

## Verdict

**`QS.TCoreOfParts`: FAITHFUL.**

`TConstCurv → ThreefoldDimension → ThreefoldDominance → NineRowsGenericFibre → NoSurface → TCore`, every name the
frozen statement of that name (all five hypotheses and the conclusion have sha256 rows; none edited). A closed
implication between closed propositions: no binders, junk values or real/complex choices of its own.

The implication is the one the sources mean, and each step of result.md's sketch is supplied by a hypothesis as
written (read against the Lean, not only the English):
- guard: `k.dl * k.hF ≠ 0` gives `k.dl ≠ 0` for `TConstCurv`; the other four parts carry `TCore`'s guard exactly;
- t varies: `TConstCurv` at `I` (prime, `J k ≤ I`, D-stable) turns `Moving k I` into `¬ ConstMod I (coord .t)`, the
  hypothesis of both threefold parts. This is (P1)'s "if t is not constant" and the constant-t branch (P5) of
  `N_proof_nodes.md` §5; the graph's a282cf5c gets "t is not constant" from X73 in the same way;
- `trdegMod I ≤ 3`: second conjunct of `ThreefoldDimension` (its `[I.IsPrime]` instance from the given primality);
- `≠ 3`: `NineRowsGenericFibre` gives `p ∈ positions`, `p ≠ 0`, `p ∈ nineRowIdeal k ≤ J k ≤ I`; at `trdegMod I = 3`
  `ThreefoldDominance` gives `DominatesPositions I` (`∀ p ∈ positions, p ∈ I → p = 0`), a contradiction;
- `≠ 2`: `NoSurface` has `TCore`'s binders verbatim (X98 §3);
- `trdegMod` is a `Cardinal`: `≤ 3` makes it a natural number, so `≤ 3, ≠ 3, ≠ 2` gives `< 2`.

The fifth hypothesis is needed: R19 §2 item 1 names four inputs, but both threefold parts assume varying t while
`TCore` covers moving primes with constant t, and `NoSurface` alone does not exclude those in dimension 3. It is a
frozen statement with its own composition (`TConstCurvOfLeaves`, independent of `TCore`), so no cycle.

## Ambiguities for the user

- **The constant-t input.** Reading 1: `TConstCurv` (P5), as written (X95 result.md; X98 §3 step 1 uses it the same
  way). Reading 2: the weaker leaf `ConstCurvAlgebraic` (trdeg ≤ 1 directly). **Recommend 1:** `TStar4OfParts` and
  `NoSurfaceOfLeaves` already need `TConstCurv`, so it adds no proof obligation.

## The check

`SW_MEM_GB=3 swarm/sw lean X105 lean/check.sh` in the worktree → **PASS** (exit 0; `review/check_run.txt`):
190 rows, 189 frozen, hashes match; 0 forbidden constructs; `lake build` exit 0, 64 sorry declarations, all whole-proof
stubs in `QS/Proofs/` (`QS/Proofs/TCoreOfParts.lean` among them); 4676 declarations, standard axioms only;
`QS.TCoreOfParts.proof` draft, `sorry: QS.TCoreOfParts`.

## Other lanes and the graph

- **The graph:** no change; a statement, no fact moves.
- **The plan:** K5's input list (R19 §2 item 1, `rounds/R20/proof_plan.md` S1: "`NoSurface`, the threefold
  statements") gains `TConstCurv`. `TCore` then waits on `TConstCurv`'s leaves too, already on `QS.N`'s tree through
  `TStar4OfParts`.
- **The proof lane** of `TCoreOfParts`: every step is first-order on the frozen statements; the only library work is
  the cardinal step (`Cardinal.lt_aleph0`-style: finite and `≤ 3`).
