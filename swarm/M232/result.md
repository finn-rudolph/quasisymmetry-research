# M232 result · 14, the binormal kernel with mixed cubic

**GAP: none.** No mathematical issue was found. X157's moving-arc steps and X177's audit of 14 agree with
every exact check this lane could run (see the cross-check below).

## 14 · `QS.BinormalMixedRigidity.proof`: proved except for named `sorry` lemmas

`QS/Proofs/BinormalMixedRigidity.lean` proves the frozen statement exactly as stated, from
`QS.RankMixed.rigidity_of`. `J` is any nonempty preconnected set, and the equality case `v = e²/8` is
included. `check.sh` lists these remaining `sorry` dependencies:

- `QS.RankMixed.row20_identity`, `row31_reduced`, `row32_identity`, `row4_reduced`, `formal_moving_arc`.
- `QS.RankOneDisk`, which is 12 and belongs to another lane. Only its `.2` (the recentered free identities)
  is used, to get `R₂₁ = Q`.

### Proved (no `sorry`)
- `RankMixedConstant.const_of_ode` (the constant-`w` step).
  - From `y y' = -ewm/4`, `m' = 1 + 2y/w` and `(w/4) y'' = φ(m, y)`, the first integral
    `F = m² + 4y²/(ew) + 16y³/(3ew²)` is constant.
  - Eliminating `m` gives `elim`, a polynomial in `y` of degree 12 with leading coefficient
    `(1024 v/(e w²))² ≠ 0`. It vanishes on `y(J)`.
  - So `y(J)` is finite, and `y` is constant on the preconnected set `J`. Only `v > 0` is used.
- `RankMixedMain.rigidity_of : RankOneDisk → Row32Identity → NoMovingArc → BinormalMixedRigidity`. The glue:
  - `Dk = 0` on `J`: if `Dk(l) ≠ 0`, a small open interval around `l` is a moving arc;
  - so `k` is constant;
  - the constant-`w` step then gives `τ` constant.
- `RankMixedRows.row21_eq`: `R₂₁ = 4DE + 2ewm`, from 12.
- `RankMixedRows.reducedRows_of`: the three degree lemmas (1–3 below) and the pivot `2w ≠ 0` give
  `ReducedRows`.
- `RankMixedMoving.noMovingArc_of`: `ReducedRows`, `Row32Identity` and `MovingArcAlgebra` give
  `NoMovingArc`.
  - The undivided equations `Q = 0` and `Da = φ` are used as they stand.
  - The pivots of `Df₂` (`2k²`) and `Df₃` (`3k²`) are divided only through `RegularOn` (`k ≠ 0`).
- `RankMixedFormal` (all proved):
  - `isMovingArc_taylor` and `movingArcAlgebra_of_formal` reduce `MovingArcAlgebra` to the formal statement
    `FormalMovingArc`, with Taylor series at one real center.
  - `IsMovingArc.flow`: the six-state flow of X157 (1) in any differential field of characteristic 0.
  - `IsMovingArc.map`: transport along ℝ-algebra maps commuting with `D`.
  - `movingArc_laurent` and `movingArc_laurent_flow`: transport to `ℂ⸨X⸩`.
- `RankMixedTable` and `RankMixedTableSources` mirror the rank-one recursion (`d.shape m`, `d.row m i`) and
  its sources (potential, `1/F`, `q`, `Λ`, longitudinal) on M205's coefficient tables. Soundness is proved
  (`rep_row`, `rep_sources`, …). This is the input side of the evaluator for lemmas 1–4 below.
- Generated data `QS/Data/RankMixedRowData.lean`: `fd2`, `r31`, `r42`, `r43`, ring-generic with `*_map`
  lemmas, written by `lean-pressure/gen/rank_mixed_rows.py`.

### Open, named `sorry` lemmas
Each is a whole-proof `sorry`. The exact statements are in `RankMixedJets.lean` (1–4) and `RankMixedFormal.lean` (5).

1. `row20_identity : Row20Identity`: `R₂₀ = 2w (Df₂ - fd₂)` on `J`, for smooth data with the tilt law,
   `InL` and `e ≠ 0`.
   - **Why open:** it needs an exact evaluation of the rank-one recursion `QS.RankOne.Data.row 2 0` in the
     state jets.
   - **Inputs:** `RegularOn` and `RiccatiOn`, to rewrite `Dτ`, `Ds`, `DK` and the source jets.
   - **Where `fd₂` comes from:** `gen/rank_mixed_rows.py` produces it, as a transcription of
     RankOneRows/RankOneSources on free jets. It agrees exactly with X157/disk.py (`swarm/M232/xcheck_disk.py`,
     `xcheck_disk.txt`).
   - **How to close:**
     - evaluate `rowO n I 2 0` (`RankMixedTable.rep_row`) on concrete `RIns`/`CIns` instances built from the
       state jets;
     - this needs variables and rates, an `Env` proof, state-jet tables through `D` of the axial parts, and a
       term-list evaluator for `fd2` (`CPoly.mono` is a product over `range code`, so `simp` cannot expand
       literal codes);
     - then compare `subO (rowO …) (table of 2w(Df₂ - fd₂))` with zero by `finalCheck`, staged as M205 did
       for degree 3.
2. `row31_reduced : Row31Reduced`: `R₃₁ = r₃₁` on `J`, given `R₂₀ = 0` on `J`. Same route at degree 3.
   `r₃₁` is affine in `f₂` with pivot `-6k²e`.
3. `row4_reduced : Row4Reduced`: `R₄₂ = r₄₂` and `R₄₃ = r₄₃` on `J`, given `R₂₀ = R₃₀ = 0` on `J`. Same route
   at degree 4. `f₃` cancels, and `f₄` does not occur (only `R₄₀` contains `f₄`).
4. `row32_identity : Row32Identity` (X177 §14 / X157 lpole.py):
   `R₃₂ + 4(Da - φ) + 2I DQ + (2y DQ - (2xy - Dy)Q)/3 = 0` on `J`, given `R₂₀ = 0` on `J`.
   - On free jets the left side equals `(w/6) D²R₂₀` **exactly** (`gen/rank_mixed_rows.py --check`,
     `multipliers`). So the hypothesis that `R₂₀ = 0` on an open set is necessary and sufficient.
   - Same evaluator at degree 3, plus `D²` of the degree-2 table.
5. `formal_moving_arc : FormalMovingArc`: in L with `e ≠ 0`, no real power series `w, iw, m, f, x, y` with
   `w(0) > 0` and `x(0) ≠ 0` satisfy `IsMovingArc (d⁄dX)`. That system is:
   - `w·iw = 1`, `Dw = 2wx`, `Dm = 1 + 2y·iw`;
   - `Q = 0`, `Da = φ`, `Df = fd₂`;
   - `r₃₁ = r₄₂ = r₄₃ = 0`.

   **References** (all ACCEPTED in X157/REVIEW §4):
   - X157 `lproject.md`/`lproject.py`, the projection lemma. The rows `(B, C₀, D₀, b₀)` of (2) are
     `Df₂ - fd₂`, `r₄₃`, `r₄₂` and `D(Df₂ - fd₂)` after solving `r₃₁ = 0` for `f₂`.
   - `lsurface.md`: no surface.
   - `lcurve.md`/`lcurve.py`: a pole of `w` on a moving arc.

   **Why open:** X157 argues with complex meromorphic germs and the analytic ODE theorem, and Mathlib v4.36 has
   no analytic ODE theory.

   **Route prepared:**
   - The system is already moved to `ℂ⸨X⸩` (`movingArc_laurent`), and the six-state flow (1) is proved there
     (`movingArc_laurent_flow`).
   - What remains is X157's elimination (resultants of the projected rows) and the place/valuation argument
     of `lcurve`. The field library `QS/Lib/MomentField*` (M207/M212) supplies the Puiseux and place tools.
   - Exact computation needed: X157's lproject eliminants, re-derived on the generated `fd2`, `r31`, `r42`,
     `r43`.

## Cross-check
`swarm/M232/xcheck_disk.py` (output in `xcheck_disk.txt`) checks `Df₂`, `R₃₁`, `R₃₂`, `R₄₂` and `R₄₃` after the
prescriptions against X157/disk.py at random rational jets, seeds 0–2. All agree exactly. So `MovingArcAlgebra`
has exactly the inputs of X157/lproject (2). `gen/rank_mixed_rows.py --check` passes
(`swarm/M232/rank_mixed_rows_check.txt`).

## Why `FormalMovingArc` is the right open statement
- **Not stronger than X157's claim.**
  - At the center, `x(0) ≠ 0` gives `G(0) ≠ 0`, so `G` is a unit in `ℝ⟦X⟧`.
  - By `IsMovingArc.flow`, the series then satisfy the explicit six-state flow (1) of lproject, and `f` is
    determined by `r₃₁ = 0` (pivot `-6we`, `w` a unit).
  - A formal solution of an explicit analytic ODE is the Taylor series of the convergent solution with the
    same initial values.
  - So the series converge, the remaining equations hold on a real arc, and X157's analytic claim applies.
- **The proof needs no analysis.**
  - lproject says its calculations use "Puiseux expansions … as in X156 §2 … No analytic continuation".
  - lcurve works in "a function field of one variable over ℂ containing `w, m, x, y, T, A`" at a pole of `w`.
  - Both are statements about the differential field generated by the series, which sits inside `ℂ⸨X⸩` by
    `movingArc_laurent`. "Nonzero on a subarc" becomes "nonzero element of the field".
  - This is the pattern M207/M212 formalized for X156 (`TaylorFieldMixedArc`, `MomentField*`).

## Route departures
- Constant `w`: X177/X157 integrate, while this lane uses an exact polynomial eliminant of degree 12
  (`RankMixedConstant`).
- Moving arc: this lane uses formal Taylor series at one center (and `ℂ⸨X⸩`) instead of analytic germs. No
  analyticity hypothesis is introduced.
- `Row32Identity` carries the hypothesis `R₂₀ = 0` on `J`. The source states the identity "after the
  prescription of `Df₂`", which means the same thing on an open set.

## Scope used in 16
`OneCircleBranch.constantOn_of_mixed` applies 14 on `Set.univ` with all rows (`HasRows`). The proof here covers
any nonempty preconnected `J`, so the use in 16 (M226) needs no change.

## Proposed changes to frozen statements
None.

## Observations
- Only `v > 0` is used, so the equality case `v = e²/8` needs no separate treatment.
- Pivots:
  - `Df₂` in `R₂₀` is `2k²`, `Df₃` in `R₃₀` is `3k²`, and `f₂` in `R₃₁` is `-6k²e`;
  - after the prescriptions, `R₃₁`, `R₄₂` and `R₄₃` are affine in `f₂`;
  - `f₃` cancels and `f₄` never occurs.
- The `R₃₂` identity equals `(w/6) D²R₂₀` exactly on free jets: the multipliers of `R₂₀` and `DR₂₀` vanish.
- Reusable lemmas:
  - `taylorHom` and `taylor_row` (any ring-generic row, along Taylor series);
  - `IsMovingArc.map` and `IsMovingArc.flow`;
  - the table mirrors `rep_row` and `rep_sources`, for other rank-one rows (13, 15).
- Suggested follow-up lanes:
  - the row evaluator that closes lemmas 1–4 (and the same rows of 13 and 15);
  - `FormalMovingArc` via `ℂ⸨X⸩` and `MomentField*`.
- The witness (`QS/Statements/BinormalMixedRigidity_witness.lean`) was left for its own lane.
