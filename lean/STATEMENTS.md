# The register of the Lean project

One row per file in `QS/Defs/`, `QS/Statements/` and `QS/Data/`. A lane adds a row `draft <ID>` for each new file;
review marks, states and freezes are the orchestrator's. `check.sh` reads it: a frozen file must have the sha256 of
its row, and a file in these directories without a row fails the check.

- **file:** relative to `lean/`. **declarations:** the Lean names it declares.
- **source:** the natural-language source (file, section, graph id); for data, the generator and its command.
- **review:** `careful (N)` for (N) and every definition it uses; `careful (the user, <date>)` for a statement the
  user has marked; `light` for everything else.
- **state:** `planned`; `draft <lane>`; `review <referee>` (under review); `reviewed <date>, <verdict>, <review
  file>` (reviewed, not frozen: say what the freeze waits for); `frozen <date>, <review file>`.
- **This file on branch `swarm` is the record** of every file's state. A lane's rows arrive with its merge; until
  then the orchestrator keeps the lane's rows here too, ending in `branch <lane>, not merged` and what the merge
  waits for.
- **sha256:** of the file (`sha256sum`), written at the freeze; empty before.
- No `|` inside a cell: the check splits rows at it.

The user's decisions that bear on the rows (8 Dec):
- The version of (N) (decided 8 Dec): B in C^∞ and u in C^1 along a closed embedded curve, with the Hessian
  definite at one point (the one-point form of M156's Corollary 2, `swarm/M156/composition.tex`, with B smooth).
  The C^6, C^2 and C^1 versions follow from Weyl's lemma (a C^1 field with curl B = 0 and div B = 0 is C^∞), which
  stays an explicit assumption (a hypothesis, never an axiom) until it is proved.
- The core of the proof is (T*_4), the four-row form; it gets its own row when its lane is briefed (its tier: the
  user's call).
- Small proofs are allowed in R19: the witnesses.
- File names below are proposals; the first brief fixes them, and the orchestrator renames a row to match.
- (N) formalized three times, independently (the user, 9 Dec): X90 (branch X90, not merged), X92 (merged 8514986,
  replaced), M168 (Fable; merged, the user's choice of English text, 9 Dec). The three forms of `QS.N` are proved
  equivalent in Lean (`swarm/X92/review/equivalence.md`, `swarm/M168/review/equivalence.md`). The rows below are
  M168's.

| file | declarations | source | review | state | sha256 |
|---|---|---|---|---|---|
| `QS/Defs/Space.lean` | `QS.E3`, `cross`, `partialDeriv`, `curl`, `divergence` | `lean/statements/N.md`, Definitions; `lean/README.md`, Conventions; (N) [2f15dd88] | careful (N) | frozen 9 Dec, `swarm/M168/REVIEW.md` | 38bd767dec303af23c25a223647dc40b6e7e7ca5bf456991a08b119ce072b769 |
| `QS/Defs/Curves.lean` | `QS.IsClosedCurve` (a periodic C^1 parametrization, injective on a period, with nonvanishing derivative), `tangentLine`, `normalPlane` | `lean/statements/N.md`, Closed curves; `lean/README.md`, Conventions (Curves); `swarm/M156/composition.tex` §0 | careful (N) | frozen 9 Dec, `swarm/M168/REVIEW.md` | 0c4fae202767db21cf90cfb4776f98210f413828f2ed5805008e15a82ed97296 |
| `QS/Defs/Pairs.lean` | `QS.IsPair` (the pairs (B, u) of (N) along a closed curve, B C^k with k ≥ 1, u C^1), `beta`, `IsEllipticAt` (ellipticity of the curve at one point) | `swarm/M156/composition.tex` §0, (eq:pair) and Ellipticity without ψ; `lean/statements/N.md`, Pairs and Ellipticity; (N) [2f15dd88] (`swarm/M126/BRIEF.md`) | careful (N) | frozen 9 Dec, `swarm/M168/REVIEW.md` | 812418497ca051225abd3fd2212f2ed86d16cd0916ba42cf04beab3bcfc99f68 |
| `QS/Statements/N.lean` | `QS.N` | `swarm/M156/composition.tex` §0, Corollary 2 (the one-point form of (N) [2f15dd88]), with B C^∞ and u C^1 and without the assumption (T) (the user, 8 Dec); English text `lean/statements/N.md` | careful (N) | frozen 9 Dec, `swarm/M168/REVIEW.md` (English text `lean/statements/N.md`, re-checked `swarm/M168/REVIEW_2.md`; equivalent to X92's and X90's `QS.N`, `swarm/M168/review/Equiv.lean`, `swarm/X92/review/Equiv.lean`; physics check `rounds/R19/N_to_physics.md`) | e3a09ed7952a0b01b9fb0ed133a8ef058cac752b69e9b3c24324892e2bd67303 |
| `QS/Statements/N_witness_pair.lean` | `QS.N_witness_pair` | witness (`rules/lean/STATEMENT_LANE.md`; `lean/statements/N.md`, Witnesses): every hypothesis of (N) but ellipticity can be met | careful (N) | frozen 9 Dec, `swarm/M168/REVIEW.md` | ea963c2968a904b48b0420c6299a7c457ec674214b1d3f0f41ca83e9811af198 |
| `QS/Statements/N_witness_elliptic.lean` | `QS.N_witness_elliptic` | witness (`lean/statements/N.md`, Witnesses): ellipticity at every point of the curve, for B C^∞ and every pair condition but curl B = 0, which fails at a point | careful (N) | frozen 9 Dec, `swarm/M168/REVIEW.md` | 3a75d3a47c3f651e343cea7cbe3d76c8e9009d29af393e5e010e57a653d42a3d |
| `QS/Statements/N_witness_elliptic_vacuum.lean` | `QS.N_witness_elliptic_vacuum` | witness (the user, 8 Dec; `lean/statements/N.md`, Witnesses): ellipticity at a point of the curve, for B C^∞ and every pair condition but [u, B] = 0, which fails at a point | careful (N) | frozen 9 Dec, `swarm/M168/REVIEW.md` | ba977ce5fab53400bd9396d0df6f566c64253d869432d5b348310e4dd7ccc999 |
| `QS/Statements/TStar4.lean` | `QS.TStar4` | (T*_4) in ideal form: `statements/N_proof_nodes.md` §4-5 with rows 0-3 (`swarm/M163/lane/result.md` Theorem A), at δ h_F ≠ 0; `rounds/R19/strategy/strategy.tex` §Axioms first, item 1 | careful (the user, 8 Dec) | frozen 9 Dec, `swarm/X91/REVIEW_1.md` (English text `lean/statements/TStar4.md`, reviewed `swarm/X91/REVIEW.md`) | 877fb61f28cc2b6086c8c2d5ea170f87ce67da6b40e0bc6372b8f1600661f92a |
| `QS/Defs/TStarChart.lean` | `QS.TStar.Coord`, `ChartRing`, `coord`, `chartDerivation` and its projection formulas | `statements/N_proof_nodes.md` §4, Laurent chart and derivation | careful (the user, 8 Dec) | frozen 9 Dec, `swarm/X91/REVIEW_1.md` | 58ae3bf7a135e0796cba39f2d52c7da3da93bddd6b1fe67d3cc5d2d8da37d9f5 |
| `QS/Defs/TStarTerms.lean` | `QS.TStar.Constants`, `symbols`, `TermTable`, `factors`, `TermTable.numerator`, `TermTable.eval` | `statements/N_proof_nodes.md` §4 and `swarm/M146/attach/rows/README.md`, fixed constants and sparse Laurent data | careful (the user, 8 Dec) | frozen 9 Dec, `swarm/X91/REVIEW_1.md` | eee73256a20d9aac911d5e38c08d9d67f818e4f3489438c1a4606ed29ca9a3aa |
| `QS/Data/TStar4.lean` | `QS.TStar.Data.D_t` through `D_e`, `R0_Xi`, `R1_W12`, `R2_W21`, `R3_H04` and their term lists | `swarm/sw run X91 lean/gen/tstar4.py` (from `swarm/M146/attach/rows/{field,rows_chart}.txt`) | careful (the user, 8 Dec) | frozen 9 Dec, `swarm/X91/REVIEW_1.md` | 6c21b94fee4b9b0a46c368689959f02afdfe53eb196bb5fa90a426ad64882773 |
| `QS/Defs/TStarSystem.lean` | `QS.TStar.fieldTable`, `rowTable`, `specialize`, `field`, `D`, `row`, `J` | `statements/N_proof_nodes.md` §§4–5 and M163 Theorem A | careful (the user, 8 Dec) | frozen 9 Dec, `swarm/X91/REVIEW_1.md` | 5584b39830c8cf0408e3b27ef734c2e0b6ee4ec405c49ccd23d1ce3347856019 |
| `QS/Statements/TStar4Proper.lean` | `QS.TStar4Proper` | `swarm/X91/BRIEF.md`, proper differential ideal witness | careful (the user, 8 Dec) | frozen 9 Dec, `swarm/X91/REVIEW_1.md` | 28babe35aa0ac963bb22e5e1631ebaf9d0f914aa97d8e0d0d06748cde0815387 |
| `QS/Statements/TStar4RowsOnly.lean` | `QS.TStar4RowsOnly` | `swarm/X91/BRIEF.md`, nonstationary zero of the four rows | careful (the user, 8 Dec) | frozen 9 Dec, `swarm/X91/REVIEW_1.md` | 2063681122c069a9c4525588cf6730dd55071cc5ba1a36f598846c7c9eb4b0f9 |
| `QS/Data/TStar4Witness.lean` | `QS.TStar.Witness.stationary`, `moving`, `stationarySums`, `movingSums` | `swarm/sw run X91 lean/gen/tstar4_witnesses.py` (integer witnesses and row block sums from the chart polynomials) | careful (the user, 8 Dec) | frozen 9 Dec, `swarm/X91/REVIEW_1.md` | 39c2379f4d9bb085343b125b3a259ef97b1fb455316677fa3b8ecc2a32679e76 |
| `QS/Defs/TStarPrimes.lean` | `QS.TStar.IsDStable`, `Moving`, `ConstMod`, `trdegMod` | `statements/N_proof_nodes.md` §5, Invariant subvarieties; `rounds/R19/formalization_plan/definitions.md` #1; English text `lean/statements/TCore.md`, Objects in the statement | careful (`swarm/M170/BRIEF.md`) | reviewed 9 Dec, FAITHFUL (the witness docstring edited as the referee proposed), `swarm/M170/REVIEW.md`; the freeze waits for the user's go | |
| `QS/Statements/TCore.lean` | `QS.TCore` | (T) at h_F ≠ 0 [a282cf5c], guarded form, in the ideal form of M156 (C4) (`swarm/M156/composition.tex` §1) with the four rows (`swarm/M163/lane/result.md` Theorem A); English text `lean/statements/TCore.md` | careful (`swarm/M170/BRIEF.md`) | reviewed 9 Dec, FAITHFUL (the witness docstring edited as the referee proposed), `swarm/M170/REVIEW.md`; the freeze waits for the user's go | |
| `QS/Statements/TCurve.lean` | `QS.TCurve` | (P4), `statements/N_proof_nodes.md` §5 ([c398917b] in chart form; M156 (C5)), at δ h_F ≠ 0 only (the source: δ ≠ 0), four rows; English text `lean/statements/TCurve.md` | careful (`swarm/M170/BRIEF.md`) | reviewed 9 Dec, FAITHFUL (the witness docstring edited as the referee proposed), `swarm/M170/REVIEW.md`; the freeze waits for the user's go | |
| `QS/Statements/TConstCurv.lean` | `QS.TConstCurv` | (P5), `statements/N_proof_nodes.md` §5 ([90f798f4] in chart form), at δ ≠ 0, four rows; English text `lean/statements/TConstCurv.md` | careful (`swarm/M170/BRIEF.md`) | reviewed 9 Dec, FAITHFUL (the witness docstring edited as the referee proposed), `swarm/M170/REVIEW.md`; the freeze waits for the user's go | |
| `QS/Statements/TStar4OfParts.lean` | `QS.TStar4OfParts` | `statements/N_proof_nodes.md` §5 ("(T*) is the conjunction of (P1)-(P5)"); `swarm/M163/lane/result.md` §3.3 Lemma 1(a), (b): `TCore → TCurve → TConstCurv → TStar4` | light | reviewed 9 Dec, FAITHFUL (the witness docstring edited as the referee proposed), `swarm/M170/REVIEW.md`; the freeze waits for the user's go | |
| `QS/Statements/TParts_witness_stationary.lean` | `QS.TParts_witness_stationary` | witness (`rules/lean/STATEMENT_LANE.md`; `lean/statements/TCore.md`, Witnesses): a D-stable prime containing J within the guard, with t constant, stationary, of transcendence degree 0 | careful (`swarm/M170/BRIEF.md`) | reviewed 9 Dec, FAITHFUL (the witness docstring edited as the referee proposed), `swarm/M170/REVIEW.md`; the freeze waits for the user's go | |
| `QS/Statements/TParts_witness_moving.lean` | `QS.TParts_witness_moving` | witness (`lean/statements/TCore.md`, Witnesses): a D-stable moving prime of transcendence degree at least 2 with t not constant (the zero ideal; the rows dropped) | careful (`swarm/M170/BRIEF.md`) | reviewed 9 Dec, FAITHFUL (the witness docstring edited as the referee proposed), `swarm/M170/REVIEW.md`; the freeze waits for the user's go | |
