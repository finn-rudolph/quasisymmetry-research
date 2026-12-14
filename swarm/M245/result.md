# M245 result · 14, the low degree rows (`R₂₀`, `R₃₂`, also `R₃₁`), and 15's `row_jets`

**GAP: none.** Every exact computation agrees with the statements as written:
- M232's identities for 14.
- M232's `Data.r31`.
- M233's `n20`, `n31`, `n32` for 15.

`R₃₂` satisfies, exactly on the open set and with the second-derivative term,
`R₃₂ + 4(Da − φ) + 2I DQ + (2y DQ − (2xy − Dy) Q)/3 = (w/6) D² R₂₀`.
So `R₂₀ = 0` on an open set is enough, as M232's REVIEW said.

## 14 · `QS.BinormalMixedRigidity.proof`: proved except for named `sorry` lemmas, two fewer

- `QS.RankMixed.row20_identity` is **proved** (no `sorry`): `RankMixedLowTwo.row20_identity_proof`.
- `QS.RankMixed.row32_identity` is **proved** (no `sorry`): `RankMixedLowThree.row32_identity_proof`.
- Both are wired into `QS/Proofs/RankMixedRows.lean`. Only the imports, the two proof terms and the docstrings
  changed. The frozen statements and the `Row…` statements of `RankMixedJets` are unchanged.
- **`Row31Reduced` is also proved, but not wired in:** `RankMixedLowThreeOne.row31_reduced_proof : Row31Reduced`
  (no `sorry`). It is outside this brief's list of proofs, so `RankMixedRows.row31_reduced` is still `sorry`; its
  docstring points to the proof. Wiring it is one line:
  `theorem row31_reduced : Row31Reduced := row31_reduced_proof`, plus `import QS.Proofs.RankMixedLowThreeOne`.
- `check.sh` (PASS) now lists these `sorry` dependencies of 14:
  - `RankDisk.exists_gauged_disk`, `reconstructed`, `row_one`, `rows` (12's physical part, through
    `RankOneDisk`);
  - `RankMixed.formal_moving_arc`, `row31_reduced` (proof available, see above), `row4_reduced`.

### What the remaining open lemmas need
- **`row4_reduced`** (degree four). See "Degree four" below. In sympy, `R₄₂ = r₄₂` and `R₄₃ = r₄₃` hold exactly,
  modulo:
  - `Df₂ = fd₂` and its derivatives up to `D⁵f₂`;
  - `Df₃ = −init₃₀/(3K)` (from `R₃₀ = 0`) and its derivatives up to `D³f₃`;
  - `K K⁻¹ = 1`.

  `f₃` cancels. The cofactors have 1056 and 663 terms.
- **`formal_moving_arc`**: unchanged from M232 (power-series algebra: lproject, lsurface, lcurve).
- **12's physical lemmas** (`RankDisk.*`): not touched. See the observation on `row21_eq` below.

## 15 · `RankSlice.row_jets`: proved in a helper, not wired in

`RankMixedLowSlice.row_jets_proof` has the statement of `QS.RankSlice.row_jets` verbatim and no `sorry`:
- `K R₂₀ = n20`, `3K R₃₁ = n31`, `6K R₃₂ = n32`, in L with `e = d₃ = 0`, on any regular set.
- It uses the `b = 0` ring forms of this lane. Each identity closes by `linear_combination q * (k² k⁻² = 1)`.

`RankSliceJets.lean` belongs to another lane, so `row_jets` there is still `sorry`. Replacing it by
`QS.RankMixed.row_jets_proof d hL he hd reg ric l` (and importing `QS.Proofs.RankMixedLowSlice`) removes that
`sorry` from 15.

## Route (departs from M232's suggestion)
M232 suggested `RankMixedTable.rep_row` with a kernel comparison. I did not use it. I used M225's coefficient
calculus and M201's differential ring `smooth J` instead. Sympy does the bookkeeping, and Lean checks every
step.
1. **Coefficients.** The row lemmas are proved by `change_coeff`:
   - `row_two_zero`;
   - `row_three_two`, `row_three_one`, `row_three_zero`;
   - `row_four_two`, `row_four_three` (these two hold for any `b`).

   Each is a combination of curl coefficients of `before m`. Those coefficients are proved in the atoms of the
   calculus (`RankRowsCoeff3`, `Coeff31`, `Coeff4`). Their right-hand sides are Lean's own `simp`/`ring_nf`
   normal forms, printed from scratch files (`scripts/leanprint.py`) and parsed back into the statements.
   Supporting modules:
   - product rules: `RankRowsJet3`, `RankRowsJet4`;
   - sources: `RankRowsSrc3*`, `RankRowsSrc4*`;
   - shapes: `RankRowsShape3`, `RankRowsShape4`.
2. **Ring forms.** Generators of `smooth J`:
   - `w = k²` and `iw = k⁻²`;
   - `xₙ = δⁿL₀`, `y₀ = τ − I`, `yₙ = δⁿτ`;
   - `s`, `fₙ = δⁿf₂`, `gₙ = δⁿf₃`.

   The rules are `δw = 2wx₀`, `δiw = −2 iw x₀` and the tilt law `δs = −h − 2y₀ iw`. Each atom gets a normal form
   computed by sympy without the relation `w·iw = 1`. That way each `Rep` lemma closes by `ring`
   (`RankRowsRing3Elem`, `Ring31Elem`, `Ring4Elem`, `Ring42Elem`, `Ring43Elem`). At degree four, each printed
   coefficient is split into sums of bounded size, each with its own `Rep` lemma.
3. **Identities.** Each one is checked at a point with `linear_combination`. The inputs are a sympy cofactor of
   `K K⁻¹ = 1` and sympy multipliers of the prescriptions. The prescriptions hold as identities of `smooth J` on
   the open set (`gF_eq_iter`, `gG_eq_iter`, via `smooth_ext`).

All generators are in `swarm/M245/scripts/`: `gen_src3/4`, `gen_stageA`, `gen_stage31`, `gen_stage4`,
`gen_ring3/31/4`, `gen_final3`, `gen_slice`.

## Degree four (status at the time of writing)
Built (no `sorry`):
- `RankRowsJet4`: the product rules of degree four, and `potential_eq`, an exact identity since the potential
  stops at degree five.
- `RankRowsSrc4`, `RankRowsSrc4b`: the sources at degree four, and `Λ` at degree three.
- `RankRowsShape4`: `shape 3`, `w₄`, `n₄`, `ℓ₄`, `before 4`, and `row_three_zero`, `row_four_two`,
  `row_four_three`.
- `RankRowsCoeff4`: the degree-four solves and the six curl coefficients, about 10⁴ symbols each.
- `RankRowsRing4`: the `f₃` jets.

Generated: `RankRowsRing4Elem`, `Ring42Elem`, `Ring43Elem` and `QS/Proofs/RankMixedLowFour.lean` (`row4_reduced_proof`).
See the end of this file for whether they build.

## Proposed changes to frozen statements
None.

## Observations
- **14 need not depend on 12.** `row21_eq` uses `RankOneDisk` only through `disk.2 … |>.recentered`. M225
  proves exactly that part without `sorry`: `QS.RankDisk.freeIdentitiesOn` (`QS/Lib/RankDiskFree.lean`) has the
  same type. Two changes would remove the four `RankDisk.*` `sorry`s from 14:
  - replace `disk.2 d J reg ric` by `QS.RankDisk.freeIdentitiesOn d J reg ric`;
  - drop the `RankOneDisk` argument of `RankMixedMain.rigidity_of`.

  Not done: both are outside this brief's files. `BinormalSliceRigidity.lean` makes the same remark for 15.
- **Hypotheses.**
  - `row32_exact` uses `h = 1`, `b = j = 0` and `d₃ = 0` (from `e ≠ 0`). The bound `e²/8 ≤ H₀₄` is never
    used.
  - `R₂₀ = 0` is needed only on an open set.
  - `row_four_two` and `row_four_three` hold for every `b`.
  - The `rep_e*` lemmas need only `b = 0`: `h`, `j` and `d₃` stay symbolic until the last `simp`.
- **Reusable for 15 and 13.**
  - 15: all of the `b = 0` ring forms apply; `row_jets_proof` uses them.
  - 13 (V, `b = 1`, `h = 0`): these parts do not depend on `b`:
    - `RankRowsJet3/4` (product rules, `H₄`, `potential_eq`);
    - the shape definitions;
    - `row_four_two`, `row_four_three`;
    - the whole generator pipeline.

    These parts specialize `b = 0` and would be regenerated with `b = 1`:
    - the source lemmas (`cf_lambda_*`, `cf_q_*` with `hb`);
    - the tilt law `δs`;
    - `selectFree`, which solves `f_m` in V.
- **Pitfalls** (for later lanes using these generators):
  - The product rule leaves `δ 2`, `δ 0` and `ev 0`. Fix: `δ_ofNat`, `map_zero`.
  - String substitution `K ↦ k^2` needs parentheses: `x ^ 2 ^ 3 = x ^ 8`.
  - `simp` needs `maxRecDepth 20000` at degree four.
  - Unexposed `def`s cannot be unfolded from another module (use `@[expose] public section`).
