# M245 result · 14, the low degree rows `R₂₀` and `R₃₂`

**GAP: none.** Both exact computations hold as M232 stated them. The identity of `R₃₂` is exact on the open
set, with the second-derivative term: `R₃₂ + 4(Da − φ) + 2I DQ + (2y DQ − (2xy − Dy) Q)/3 = (w/6) D² R₂₀`.
So `R₂₀ = 0` on an open set is enough, as M232's REVIEW said.

## 14 · `QS.BinormalMixedRigidity.proof`: still proved except for named `sorry` lemmas, two fewer

- `QS.RankMixed.row20_identity` is **proved** (no `sorry`). It is `RankMixedLowTwo.row20_identity_proof`.
- `QS.RankMixed.row32_identity` is **proved** (no `sorry`). It is `RankMixedLowThree.row32_identity_proof`.
- Both are wired into `QS/Proofs/RankMixedRows.lean`. Only the imports, the two proof terms and their
  docstrings changed. The frozen statements and the statements `Row20Identity`/`Row32Identity` of
  `RankMixedJets` are unchanged.
- `sorry` dependencies of 14 that remain (none of them in this brief):
  - `row31_reduced`, `row4_reduced`, `formal_moving_arc`;
  - `QS.RankOneDisk` (12), which `row21_eq` uses. See the observations: it can be dropped.

### What the remaining open lemmas need
- **`row31_reduced`** (degree three; the cheapest next step). The M245 pipeline below applies at `(3,1)`:
  1. `row_three_one`, the analogue of `RankRowsShape3.row_three_two`, by `change_coeff`. It needs the
     coefficients `(2,1)` of `E₂ B₃` and `(1,2)` of `E₁ B₃`.
  2. Those two coefficients from `scripts/gen_stageA.py`. Every `w₃, n₃, ℓ₃` coefficient they use is
     already proved.
  3. Their ring elements from `scripts/gen_ring3.py`.
  4. A sympy multiplier for `R₃₁ − r₃₁` modulo `R₂₀` and `DR₂₀`. `R₂₀ = 0` on the open set gives `Df₂ = fd₂`
     through the pivot `2w`.
  5. The closing step is `linear_combination`, with `K K⁻¹ = 1` and the hypothesis `R₂₀ = 0` (and its
     derivative).
- **`row4_reduced`** (degree four). It needs everything above at degree four:
  - the product rules of degree four (`cf_mul_ij`, `i + j = 4`) and the sources and their inverse
    (`gen_src3.py` at degree four);
  - the shape `S₃, w₄, n₄, ℓ₄` and `before 4`;
  - the generators up to `δ⁴`.
  Then it compares with `r₄₂, r₄₃` modulo `R₂₀, R₃₀` and their derivatives. `f₃` should cancel. The ring
  elements grow by about a factor of 5, so the curl coefficients need finer chunks and the heartbeat budget
  `2·10⁶` per `ring`.
- **`formal_moving_arc`**: unchanged from M232 (power series algebra: lproject, lsurface, lcurve). These
  rows don't touch it.

## Route (departs from M232's suggestion)
M232 suggested `RankMixedTable.rep_row` with a kernel table comparison. I did not use it. I used M225's
coefficient calculus and M201's differential ring `smooth J` instead:
- **Degree two (`QS/Lib/RankRowsTwo.lean`).**
  - `row_two_zero`: `R₂₀ = 2 [E₂B₂]₂₀ − [E₁B₂]₁₁ + 2K Df₂` for `b = 0`.
  - The two coefficients come from M225's degree-two shape (`RankDiskRecenter`).
  - `row_two_zero_closed`: `R₂₀ = 2K Df₂ + initialTwoZero` under the tilt law, for any `b = 0` data. The
    shear `j` and `d₃` stay general.
  - `RankMixedLowTwo` compares this with `Data.fd2` in L.
  - Sympy check: `scripts/r20_closed.py`.
- **Degree three, coefficients (`QS/Lib/RankRowsJet3`, `RankRowsSrc3`, `RankRowsSrc3b`, `RankRowsShape3`,
  `RankRowsCoeff3`).**
  - Product rules `cf_mul_21/12/30/03`.
  - The fourth-order potential remainder `H₄`.
  - The degree-three sources and inverse sources, and `λ` for `b = 0`.
  - The shape `S₂, w₃, V₃, n₃, Z₃, ℓ₃` and `before 3`.
  - `row_three_two`: `R₃₂ = [E₂B₃]₁₂ − 3 [E₁B₃]₀₃`.
  - The coefficients of `w₃, n₃, A₃` and the two curl coefficients, in the state atoms.
  - The generated files are written by `scripts/gen_src3.py` and `scripts/gen_stageA.py`; their forms are
    read back from Lean's simp normal forms.
- **Degree three, ring (`QS/Lib/RankRowsRing3`, `RankRowsRing3Elem`).**
  - Generators `w = k²`, `iw = k⁻²`, `xₙ = δⁿL₀`, `y₀ = τ − I`, `yₙ = δⁿτ`, `s`, `fₙ = δⁿf₂`, with
    `δw = 2wx₀`, `δiw = −2 iw x₀` and `δs = −h − 2y₀ iw` (tilt law, `b = 0`).
  - `scripts/gen_ring3.py` writes the sympy normal forms of `w₂ … ℓ₃` and of both curl coefficients. It
    does not use the relation `w·iw = 1`, so each `Rep` lemma closes by one `ring`.
  - Two of those use `maxHeartbeats 2000000`, with a comment.
  - `rep_eR32 : Rep eR32 (row 3 2)`.
- **Final step (`QS/Proofs/RankMixedLowThree`, written by `scripts/gen_final3.py`).**
  - `row32_exact` is the identity above, at every point of `J`, under `InL`, `e ≠ 0`, `RegularOn J` and
    `RiccatiOn J`.
  - It closes by `linear_combination cofactor * (K K⁻¹ = 1)`. The cofactor has 111 terms; sympy found it
    (`scripts/cofactor.lean.txt`).
  - `row32_identity_proof` then uses `D²R₂₀ = 0` on the open set (`deriv_deriv_eq_zero`).
- Build time: `RankRowsRing3Elem` takes about 2.5 min on one core and `RankMixedLowThree` about 15 s.

## Proposed changes to frozen statements
None.

## Observations
- **14 need not depend on 12.** `row21_eq` uses `RankOneDisk` only through `disk.2 … |>.recentered`. M225
  proves exactly that part without `sorry`: `QS.RankDisk.freeIdentitiesOn` (`QS/Lib/RankDiskFree.lean`)
  has the same type. Replacing `disk.2 d J reg ric` by `QS.RankDisk.freeIdentitiesOn d J reg ric`, and
  dropping the `RankOneDisk` argument of `RankMixedMain.rigidity_of`, removes 12 from the dependencies of
  14. I did not change it because it is outside this brief's files. This is the same remark as
  `BinormalSliceRigidity.lean` makes for 15.
- **Hypotheses.** Of `InL`, `row32_exact` uses `h = 1`, `b = 0`, `j = 0`, and `d₃ = 0` (which follows from
  `e ≠ 0`). The bound `e²/8 ≤ H₀₄` is not used. `R₂₀ = 0` is needed only on the open set, through
  `D²R₂₀`.
- **Reusable for 15** (L with `e = 0`, so `b = 0` and `d₃` free):
  - `RankRows.row_two_zero_closed` holds for any `b = 0` data with the tilt law;
  - `RankRowsShape3.row_three_two`, the whole of `RankRowsCoeff3`, and `rep_eR32` assume only `b = 0`.
    `h`, `j` and `d₃` stay symbolic until the last `simp` of `row32_exact`.
  - So the exact `R₂₀` and `R₃₂` for 15 are available as ring elements.
- **Not directly reusable for 13** (V has `b = 1`, `h = 0`). The degree-three source lemmas specialize
  `b = 0` (`cf_lambda_*`, the tilt law `δs`). Still:
  - the scripts are parametric enough to rerun with `b = 1`;
  - the product rules (`RankRowsJet3`), the potential remainder `H₄` and the shape definitions do not
    depend on `b`.
- **Pitfall (generated `simp` sets in `smooth J`).** The product rule leaves `δ 2`, `δ 3` (numerals) and
  `ev 0`, `δ 0`. `RankMixedLowThree.δ_ofNat` and `map_zero` handle these.
- **Lean-printed normal forms.** Reading back `simp`'s normal form (via `trace_state` in a scratch file,
  `scripts/leanprint.py`) and then proving the stated form by `conv_lhs => simp …; ring` was more reliable
  than predicting it.
