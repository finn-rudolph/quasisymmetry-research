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
- (N) redone (the user, 9 Dec): lane X92 wrote the (N) rows afresh, its English text first. X90's version (branch
  X90; reviewed 8 Dec, FAITHFUL, `swarm/X90/REVIEW_1.md` and `REVIEW_2.md` there) stays unmerged as an independent
  check: X92's careful referee proved the two forms of `QS.N` equivalent in Lean (`swarm/X92/review/equivalence.md`).
- (N) written a third time (the user, 9 Dec): lane M168 (Fable) writes the (N) rows from scratch on branch M168 (based
  on 4ae2258, before X92's merge), independent of X90 and X92; its referee proves its `QS.N` equivalent to X92's; then
  the user chooses the English text (and with it the Lean) to keep. The rows below are X92's until then.

| file | declarations | source | review | state | sha256 |
|---|---|---|---|---|---|
| `QS/Defs/Space.lean` | `QS.E3`, `QS.E3.cross`, `partialCoord`, `div`, `curl` | `lean/README.md`, Conventions; (N) [2f15dd88], `statements/N_closed_axis.md` | careful (N) | reviewed 9 Dec, FAITHFUL, `swarm/X92/REVIEW.md`; freeze with `QS.N` (the user's go) | |
| `QS/Defs/Curves.lean` | `QS.ClosedCurve`, `ClosedCurve.tangentLine`, `ClosedCurve.normalPlane` | `lean/README.md`, Conventions (Curves); (N) [2f15dd88] | careful (N) | reviewed 9 Dec, FAITHFUL, `swarm/X92/REVIEW.md`; freeze with `QS.N` (the user's go) | |
| `QS/Defs/Pairs.lean` | `QS.PairConditions`, `QS.IsPair`, `QS.axisBeta`, `QS.EllipticAt` | (N) [2f15dd88] (`swarm/M126/BRIEF.md`); `swarm/M156/composition.tex` §0-2 (the one-point form) | careful (N) | reviewed 9 Dec, FAITHFUL, `swarm/X92/REVIEW.md`; freeze with `QS.N` (the user's go) | |
| `QS/Statements/N.lean` | `QS.N` | (N) [2f15dd88] in the one-point form of M156's Corollary 2 (`swarm/M156/composition.tex`), with B C^∞ and u C^1 (the user, 8 Dec) | careful (N) | reviewed 9 Dec, FAITHFUL, `swarm/X92/REVIEW.md`; `lean/statements/N.md` cut to paper style (the user) and re-checked (`swarm/X92/REVIEW_2.md`); equivalent to X90's `QS.N` (proved, `swarm/X92/review/Equiv.lean`); freeze waits for the user's reading of `N.md` and go | |
| `QS/Statements/N_witness_pair.lean` | `QS.N_witness_pair` | witness (`rules/lean/STATEMENT_LANE.md`): every hypothesis of (N) but ellipticity can be met | careful (N) | reviewed 9 Dec, FAITHFUL, `swarm/X92/REVIEW.md`; freeze with `QS.N` (the user's go) | |
| `QS/Statements/N_witness_elliptic.lean` | `QS.N_witness_elliptic` | `swarm/X92/BRIEF.md`, ellipticity witness with the curl equation dropped | careful (N) | reviewed 9 Dec, FAITHFUL, `swarm/X92/REVIEW.md`; freeze with `QS.N` (the user's go) | |
| `QS/Statements/N_witness_elliptic_vacuum.lean` | `QS.N_witness_elliptic_vacuum` | witness (the user, 8 Dec): ellipticity at a point of the curve for B C^∞ and every pair condition but [u, B] = 0 | careful (N) | reviewed 9 Dec, FAITHFUL, `swarm/X92/REVIEW.md`; freeze with `QS.N` (the user's go) | |
| `QS/Statements/TStar4.lean` | `QS.TStar4` | (T*_4) in ideal form: `statements/N_proof_nodes.md` §4-5 with rows 0-3 (`swarm/M163/lane/result.md` Theorem A), at δ h_F ≠ 0; `rounds/R19/strategy/strategy.tex` §Axioms first, item 1 | careful (the user, 8 Dec) | reviewed 8 Dec, FAITHFUL, `swarm/X91/REVIEW_1.md`; freeze next; English text `lean/statements/TStar4.md` reviewed 9 Dec (`swarm/X91/REVIEW.md`) | |
| `QS/Defs/TStarChart.lean` | `QS.TStar.Coord`, `ChartRing`, `coord`, `chartDerivation` and its projection formulas | `statements/N_proof_nodes.md` §4, Laurent chart and derivation | careful (the user, 8 Dec) | reviewed 8 Dec, FAITHFUL, `swarm/X91/REVIEW_1.md`; freeze next | |
| `QS/Defs/TStarTerms.lean` | `QS.TStar.Constants`, `symbols`, `TermTable`, `factors`, `TermTable.numerator`, `TermTable.eval` | `statements/N_proof_nodes.md` §4 and `swarm/M146/attach/rows/README.md`, fixed constants and sparse Laurent data | careful (the user, 8 Dec) | reviewed 8 Dec, FAITHFUL, `swarm/X91/REVIEW_1.md`; freeze next | |
| `QS/Data/TStar4.lean` | `QS.TStar.Data.D_t` through `D_e`, `R0_Xi`, `R1_W12`, `R2_W21`, `R3_H04` and their term lists | `swarm/sw run X91 lean/gen/tstar4.py` (from `swarm/M146/attach/rows/{field,rows_chart}.txt`) | careful (the user, 8 Dec) | reviewed 8 Dec, FAITHFUL, `swarm/X91/REVIEW_1.md`; freeze next | 6c21b94fee4b9b0a46c368689959f02afdfe53eb196bb5fa90a426ad64882773 |
| `QS/Defs/TStarSystem.lean` | `QS.TStar.fieldTable`, `rowTable`, `specialize`, `field`, `D`, `row`, `J` | `statements/N_proof_nodes.md` §§4–5 and M163 Theorem A | careful (the user, 8 Dec) | reviewed 8 Dec, FAITHFUL, `swarm/X91/REVIEW_1.md`; freeze next | |
| `QS/Statements/TStar4Proper.lean` | `QS.TStar4Proper` | `swarm/X91/BRIEF.md`, proper differential ideal witness | careful (the user, 8 Dec) | reviewed 8 Dec, FAITHFUL, `swarm/X91/REVIEW_1.md`; freeze next | |
| `QS/Statements/TStar4RowsOnly.lean` | `QS.TStar4RowsOnly` | `swarm/X91/BRIEF.md`, nonstationary zero of the four rows | careful (the user, 8 Dec) | reviewed 8 Dec, FAITHFUL, `swarm/X91/REVIEW_1.md`; freeze next | |
| `QS/Data/TStar4Witness.lean` | `QS.TStar.Witness.stationary`, `moving`, `stationarySums`, `movingSums` | `swarm/sw run X91 lean/gen/tstar4_witnesses.py` (integer witnesses and row block sums from the chart polynomials) | careful (the user, 8 Dec) | reviewed 8 Dec, FAITHFUL, `swarm/X91/REVIEW_1.md`; freeze next | 39c2379f4d9bb085343b125b3a259ef97b1fb455316677fa3b8ecc2a32679e76 |
