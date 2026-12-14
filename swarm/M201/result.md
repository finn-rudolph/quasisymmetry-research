# M201 result · A genuine `QS.RowLift.Model` from the smooth data of 19

**No GAP.** The first obligation of [M190 §2](../M190/result.md#2-remaining-derivation-from-physical-inputs)
is proved in Lean without `sorry`: the smooth data and relations of 19 form a model of M190's disk derivation,
on the correct domain, with every side condition proved. The three certified row theorems apply to this model,
pointwise and as vanishing statements. The second obligation is still open: the identification of the four input
jets with the frozen rows. I state it exactly as the Lean proposition `InputIdentification` and use it only as
an explicit hypothesis. An exact rational check against X175's transliteration of the frozen recursion
supports it (CLAIM, internally checked). No frozen file was changed. `swarm/sw lean-pressure M201 check.sh`
passes on the final commit ("Checks").

## 1. Exact claim

All of the following are in `lean-pressure/QS/Lib/PressureRowModel*.lean`, namespace `QS.PressureRowModel`.

- **The ring** (`PressureRowModelRing`). For `J : Set ℝ`, `smooth J : Subalgebra ℝ (↥J → ℝ)` consists of the
  functions on `J` whose extension by zero is `C^∞` on `J`, that is, restrictions of functions `C^∞` on `J`.
  For open `J`:
  - `D hJ : Derivation ℝ (smooth J) (smooth J)` differentiates the extension and restricts it to `J`;
  - `δ hJ := (D hJ).restrictScalars ℤ` is the derivation over ℤ that `Model` expects;
  - `ev l` (for `l ∈ J`) is the evaluation, an ℝ-algebra map;
  - `lift J f` is the element defined by a function `f`;
  - `ev_δ_of`: if `ev l a = f l` on `J`, then `ev l (δ a) = deriv f l` on `J`.
- **The variables** (`PressureRowModelVars`). `vars d i : ℝ → ℝ` gives the 39 pilot variables of
  `QS/Data/RowLiftBase.lean` as functions of arclength, built from `d : PressureData`:

  | slots | pilot | value |
  |---|---|---|
  | 0–4 | `k ki nu ni x` | `k`, `k⁻¹`, `n`, `n⁻¹`, `x = -nσ` |
  | 5–11 | `P0`–`P6` | `D^i p_d`, `p_d = Dk/k + x` |
  | 12–18 | `T0`–`T6` | `D^i Y_c`, `Y_c = τ - I₂ + n/k²` |
  | 19–24 | `a b c d a3 c3` | `a₁₁ b₁₁ a₂₂ b₂₂ a₃₁ a₃₃` |
  | 25–34 | `b20 … e04` | `b 2 0, b 1 1, b 0 2, b 3 0, b 2 1, b 1 2, b 3 1, b 2 2, b 1 3, b 0 4` |
  | 35–38 | `I2 I4 pp pp2` | profile constants |

  The other indices are 0.
- **The model** (`PressureRowModel`):
  - `model_of_ratesOn : d.RegularOn J → d.RatesOn J → QS.RowLift.Model (point d J) (δ h.isOpen)`, where
    `point d J i = lift J (vars d i)`;
  - `model_of_riccatiOn` (from `RiccatiOn`), `model_of_P4` (from P4; only Riccati is used);
  - `model_of_hasPressureRows`: for a physical disk with its pairs (`HasPressureRows`), a model on all of ℝ.
- **The evaluation for the later proof.** `inputValue d p l := QS.Cert.eval (fun i => vars d i l) p` is the
  value of a pilot polynomial at arclength `l`. The lemmas:
  - `ev_eval_point`: `ev l (eval (point d J) p) = inputValue d p l`;
  - `contDiffOn_inputValue`: `inputValue d p` is `C^∞` on `J`;
  - `rates_at`, `consts_at`, `guards_at`: the model's rates, constants and guards at a point;
  - `deriv_inputValue_of_check`: M190's `derivStep` at a point. A kernel-checked `checkDeriv 0 0 rates P Q`
    gives `deriv (inputValue d P) l = inputValue d Q l`;
  - `rates_lift`, `consts_lift`: any family `f i`, `C^∞` on `J`, with pointwise rates for *any* rate list,
    meets the ring hypotheses of `derivStep` and `checkDeriv_sound_supp`. A port with more variables than 39
    can use this;
  - `coeff_D`, `coeff_D_eq_δ`: the frozen `Pressure.D` is the derivative of every coefficient function
    (unconditionally). On `J` it is `δ` of the lifted coefficient.
- **The row theorems as a downstream caller uses them** (`PressureRowModelRows`):
  - `row_C_at`, `row_M_at`, `row_N_at`: `row_C/M/N_model` evaluated at `l ∈ J`. Every `δ^j` becomes
    `deriv` iterated `j` times of `inputValue d jet_* `, and every multiplier becomes `inputValue d mult_*`.
  - `C_of_inputs`, `M_of_inputs`, `N_of_inputs`, `reduced_of_inputs`: if the input rows vanish on `J`, then
    so do the reduced rows (Q₂, C₃₂ ⇒ C; Q₂, C₃₂, Q₃ ⇒ M; Q₂, C, M, C₄₃ ⇒ N).
- **The remaining obligation, stated** (`PressureRowModelRows`):
  - `PilotRegime d := j₂ = 0 ∧ j₄ = 0 ∧ b 0 3 = 0`;
  - `InputsIdentifiedOn d J`: for `l ∈ J`, `inputValue d jet_Q2_0 l = 3·Q d 2 l`,
    `jet_C32_0 ↦ 24·C d 3 2`, `jet_Q3_0 ↦ 12·Q d 3`, `jet_C43_0 ↦ 360·C d 4 3`;
  - `InputIdentification := ∀ d J, d.RegularOn J → d.RatesOn J → PilotRegime d → InputsIdentifiedOn d J`;
  - `reduced_of_P5 : RegularOn → RatesOn → InputsIdentifiedOn d J → P5 d J →` (C, M, N vanish on `J`);
  - `physical_reduced : InputIdentification → D.HasPressureRows c → j₂ = j₄ = 0 →` (C, M, N vanish on ℝ).
- **Physical existence** (`PressureRowModelPhysical`, separate because it uses 19's stub):
  `exists_physical_model`. Every disk with `IsBoozerDisk` and `InGauge` has pairs with the radial split, data
  regular on ℝ, and a model on ℝ. It goes through `QS.PressureRows.proof.1`, which is still `sorry`.

## 2. Status per declaration

| declaration | status |
|---|---|
| `model_of_ratesOn`, `model_of_riccatiOn`, `model_of_P4`, `model_of_hasPressureRows` | proved (axioms `propext`, `Classical.choice`, `Quot.sound`) |
| `ratesOn_of_riccatiOn`, `contDiffOn_vars`, `deriv_vars_*` | proved |
| `smooth`, `D`, `δ`, `ev`, `lift`, `ev_δ_of`, `ev_δ_iterate`, `δ_lift` | proved |
| `inputValue`, `ev_eval_point`, `rates_at`, `consts_at`, `guards_at`, `contDiffOn_inputValue`, `deriv_inputValue_of_check`, `rates_lift`, `consts_lift`, `coeff_D`, `coeff_D_eq_δ` | proved |
| `row_C_at`, `row_M_at`, `row_N_at`, `C/M/N_of_inputs`, `reduced_of_inputs`, `reduced_of_P5`, `physical_reduced` | proved (with `InputsIdentifiedOn` / `InputIdentification` as explicit hypotheses in the last two) |
| `exists_physical_model` | proved from frozen 19 (`QS.PressureRows.proof`, `sorry`). Its axioms include `sorryAx` only through that stub |
| `InputIdentification` (the second obligation) | **not proved**: a `def … : Prop`, only ever a hypothesis. Evidence in §5 |

No named `sorry` lemma was introduced, and no frozen statement was assigned to M201. The axioms of the main
declarations are in [axioms.txt](axioms.txt).

## 3. Route, domain and side conditions

- **Domain.** The physical rows hold on all of ℝ (`HasPressureRows` uses `Set.univ`). The abstract identities of
  19 hold on any open arclength set. I therefore work on an arbitrary open `J`, so `Set.univ` is a special case.
- **Why this ring.** The derivative on arbitrary functions `ℝ → ℝ` is not a derivation: `deriv` is 0 at
  non-differentiable points (X175 says so too). Functions smooth only on `J` carry junk values off `J`. The
  subalgebra of `↥J → ℝ` removes both problems:
  - evaluation at every point of `J` is a ring map;
  - on open `J` the value of `deriv` at `l ∈ J` depends only on the germ (`Filter.EventuallyEq.deriv_eq`).

  Leibniz is `deriv_mul` at interior points. Additivity and ℝ-linearity follow because extension by zero is
  additive, multiplicative and ℝ-linear (`extend_add/mul/smul`). Only `1` is not preserved, and on `J` it is
  constant. This needs no fraction field of germs, which the plan warns against, and no Taylor series. The
  rows are identities on `J`, and evaluation at every point recovers them.
- **Departure from the plan.** [The implementation plan](../../rounds/R24/formalization/implementation.md#mathematical-producer-and-consumers)
  mentions Taylor series as one specialization. I used functions on `J` instead: one model covers every point,
  and no jet-at-a-point argument is needed to return to identities in `l`. A Taylor model at a point is the
  composite of `ev`-style maps and is not needed here.
- **Side conditions, each proved from the frozen predicates:**
  - **Openness** of `J`: `RegularOn.isOpen`.
  - **Smoothness of every variable**, including the top variables `P6, T6`, the cosines `a₃₁, a₃₃` and the
    constants: `contDiffOn_vars`. It uses `ContDiffOn.deriv_of_isOpen` for the iterates `D^i p_d`, `D^i Y_c`
    and `k ≠ 0` for `k⁻¹`, `Dk/k` and `n/k²`.
  - **The guards** `k·k⁻¹ = 1` and `n·n⁻¹ = 1`: from `k > 0` (used only as `k ≠ 0`) and from `n ≠ 0`.
  - **Rate of k and k⁻¹.** It holds by the definition of `p_d` wherever `k ≠ 0` (`deriv_k_eq`), so the first
    clause of `RatesOn` is not needed.
  - **Rate of x.** It is the second clause of `RatesOn`. `ratesOn_of_riccatiOn` derives it from `RiccatiOn`:
    the residual is `-n/k²` times Riccati, so only `k ≠ 0` is used and not `n ≠ 0`.
  - **Oscillators** `a' = -n b`, `b' = n a`, `c' = -2n d`, `d' = 2n c`: `RegularOn.modes` at the slots `(1,1)`
    and `(2,2)`.
  - **Chains** `P_i' = P_{i+1}`, `T_i' = T_{i+1}` for `i ≤ 5`: by definition (`rfl`).
  - **Constants**: `deriv_const`.
- **Instance pitfall (fixed).** For a subalgebra, `Derivation ℤ ↥S ↥S` elaborates with the subalgebra's own
  ℤ-algebra and semiring instances. These are defeq to the instances that `Model x δ` builds from `[CommRing A]`,
  but not syntactically equal, so rewriting `δ`-terms taken from `row_*_model` failed. The fix gives
  `δ` the type `IntDerivation (smooth J)`, a reducible `abbrev` for `Derivation ℤ A A` elaborated through
  `[CommRing A]`. Every downstream rewrite then works. This is worth reusing for any other model.

## 4. Downstream check

`row_C_at`, `row_M_at`, `row_N_at` instantiate M190/M200's `row_*_model` with `(point d J, δ h.isOpen,
model_of_ratesOn h hR)` and evaluate the result at `⟨l, hl⟩`. The proofs only rewrite with `ev_eval_point` and
`ev_δ_of`, iterated up to four times for `jet_Q2_0` in row N. The vanishing forms use the target multiplier
`[(-1, 0)]`, which evaluates to `-1` (`eval_target`), and `δ 0 = 0`. So derivatives of vanishing rows need no
separate argument. `QS/Tests/PressureRowModelControls.lean` applies the same theorems to concrete data:

- **Non-vacuity.** I take 19's increment witness without its pressure: `g = 1`, `n = -1`, `k = 1`, `τ = σ = 0`,
  `I₂ = -1`, every pair `(cos ml, -sin ml)`. In Lean these data are `RegularOn Set.univ` and `RiccatiOn
  Set.univ`, so they give a `Model`. `row_C_at` and the N chain apply to them, and the pilot variables have
  the expected values (`k = ki = 1`, `x = P0 = T0 = 0`, `a = cos l`).
- **δ is d/dl.** `δ (lift ℝ sin) = lift ℝ cos`. On `(0, 1)`, `δ` sends `t ↦ (if t ≤ 0 then 0 else t²)` to
  `t ↦ 2t`; that function is not smooth on ℝ, only on `(0, 1)`.

## 5. Remaining obligations and scope

1. **`InputIdentification`, the second half of M190 §2.** In the pilot regime it says
   `jet_Q2_0, jet_C32_0, jet_Q3_0, jet_C43_0` evaluated by `inputValue` equal `3 Q₂, 24 C₃₂, 12 Q₃, 360 C₄₃`
   of the frozen recursion (`QS.Pressure.Q`, `QS.Pressure.C`). The statement is exact; its hypotheses are
   `RegularOn J`, `RatesOn J` and `PilotRegime`. A proof must port the frozen recursion through shape degree
   4 as a symbolic computation and show that it commutes with evaluation. The tools for this are here:
   - `coeff_D_eq_δ` (frozen `D` = `δ` on `J`);
   - `rates_lift` / `deriv_inputValue_of_check` (symbolic `D` steps at a point);
   - `contDiffOn_inputValue`.

   The port also needs rates for variables that the pilot rows lose by cancellation:
   - the sines `b₃₁, b₃₃` of the cubic pairs, which the shape at m = 4 differentiates;
   - `b 4 0`, `b 5 j`, `I₆`, `pp4`.

   `rates_lift` accepts any such list.
   - **Evidence (CLAIM, internally checked).** [dict_check.py](dict_check.py), output
     [dict_check.txt](dict_check.txt). It decodes the committed jets and evaluates them at the values of `vars`
     (transcribed from the Lean definition) at `l = 0`. It compares them in exact rational arithmetic with X175's
     transliteration of the frozen Lean (`swarm/X175/review/rows_check.py`, imported unchanged; coefficient
     functions are rational power series, so `D` is the true derivative).
     - All four rows agree on 5 plateau draws with all six pairs and on 2 plateau draws without pairs. The
       data satisfy Riccati, and the strengths include `b 4 0`, `b 5 j` and nonzero `I₆`, `pp4`.
     - Four controls disagree as they must: variable transform (`j₂, j₄ ≠ 0`); `b 0 3 ≠ 0`; slots `e31 ↔ e13`
       swapped; slots `a3 ↔ c3` swapped.

     So the dictionary of `vars` is the right one for the second obligation, including the slots that `Model`
     does not constrain. This tests the transliteration, not the Lean terms, and random points are not a proof.
   - **sha256 of the inputs.** `dict_check.txt` was produced by this revision of the script:

     ```
     622a391616ab9800481fe1cf783e1a3caacb19ce638a181666616a2988b02a8f  lean-pressure/QS/Data/RowLiftJetQ2.lean
     792c2c8d155bc991c435f9e42b6fa067c94a25cc68a669e964cf610f25314727  lean-pressure/QS/Data/RowLiftJetC32.lean
     fad14fa59d350b41b4622417480113128861c896cf03275e88a1802ce382ab00  lean-pressure/QS/Data/RowLiftJetQ3.lean
     1eb33e5e587f8dafcfa5c3ac69543162a7a3be216da752763767cc8f6b868dca  lean-pressure/QS/Data/RowLiftJetC43.lean
     2ca659a21c62698806181bc6f30a24cf383d2eb4f1256652ed23d8ba5726cb1b  lean-pressure/QS/Data/RowLiftBase.lean
     2936273252667f4217d1754ffb0b5764c7dc84b3e31ffb4d0cc759e0a8aeaee9  swarm/X175/review/rows_check.py
     02a822c6e1aa19f7a37611232e59265b37fe8c1ec2a9062741bb79b816b56877  swarm/M201/dict_check.py
     ```

     Command: `SW_TIMEOUT=900 swarm/sw run M201 swarm/M201/dict_check.py` (3 s).
2. **Scope of the pilot.** These limits are inherited from M190 and are not new:
   - **Regime.** Only the plateau `j₂ = j₄ = B₀₃ = 0`. `CompatibleOn` gives `B₀₃ = 0`, and it gives `j₂ = j₄ = 0`
     in the branch with a tested pair. In the branch where every pair is absent, `j₂, j₄` stay free
     (variable transform), and the pilot does not cover that case. `physical_reduced` therefore asks for
     `j₂ = j₄ = 0` explicitly. Mathematically this is the variable-transform branch, which needs its own
     certificate (X162 `variable.txt`).
   - **Rows.** Only `Q₂, C₃₂, Q₃, C₄₃ → C, M, N`. The other six rows (`C₄₂, Q₄, C₅₂, C₅₃, C₅₄, Q₅`) and the
     increments of 19 are not part of the pilot.
   - **Physical input.** `QS.PressureRows.proof` itself (19) is still `sorry`. `model_of_hasPressureRows` and
     `physical_reduced` assume its conclusion; only `exists_physical_model` calls the stub.
3. **The model itself is regime-independent.** `Model` has no field involving `j₂`, `j₄`, pressure, `g`,
   periodicity or the reconstruction, so `model_of_ratesOn` holds in both branches of `CompatibleOn` and
   without it. The regime enters only through `InputIdentification`.

## 6. Checks

- **`check.sh` on the final Lean commit f2eff3b:** `swarm/sw lean-pressure M201 check.sh` PASS, output in
  [check_run.txt](check_run.txt):
  - 88 register rows, 65 frozen, 0 forbidden hits, build exit 0;
  - the only `sorry`s are the 26 frozen `X.proof` stubs;
  - 3002 declarations pass the axiom audit.

  Later commits change only `swarm/M201/`.
- **No register rows.** All new files are in `QS/Lib` and `QS/Tests`, which need none. Frozen files,
  `QS/Data`, the generators, the original tests and `QS/Proofs/PressureRows.lean` are unchanged.
- **Builds.** Every module builds without warnings in the 4 GB share. Only the Rows module imports the large row
  certificates; it reuses their cached oleans.

## 7. Proposals and observations

- **Frozen statements.** I propose no change; none looks false, too weak or too strong for this use.
- **Proposed careful statement.** `InputIdentification` (§1, §5) could be reviewed and frozen as the target of
  the second obligation. Its English: on an open arclength set where the data of 19 are regular and satisfy the
  shifted rates, and in the plateau regime (`j₂ = j₄ = B₀₃ = 0`), the four pilot polynomials evaluated at the
  data equal 3, 24, 12 and 360 times the frozen rows `Q₂, C₃₂, Q₃, C₄₃`.
- **Hypotheses not needed for the model:**
  - the first clause of `RatesOn` (it is automatic from the definition of `p_d` when `k ≠ 0`);
  - `k > 0` beyond `k ≠ 0`;
  - the oscillator laws of the slots `(3,1), (3,3), (4,2), (4,4)` (only smoothness of `a₃₁, a₃₃` is used);
  - `CompatibleOn`, periodicity, `HasReconstruction`, and the rows of P4–P6.
- **RiccatiOn and RatesOn.** `RiccatiOn ⇒ RatesOn` needs only `k ≠ 0` (`ratesOn_of_riccatiOn`). The converse
  needs `n ≠ 0`.
- **Reusable lemmas:**
  - `IntDerivation` (the instance-path fix of §3);
  - `ev_δ_of` (a derivative transfers to any function that agrees on `J`, with no regularity of that function);
  - `rates_lift` (pointwise rates give ring-level rates for any rate list);
  - `coeff_D` (the frozen `D` is the coefficientwise derivative, unconditionally).

## 8. Files

- `lean-pressure/QS/Lib/PressureRowModelRing.lean`: the differential ring.
- `lean-pressure/QS/Lib/PressureRowModelVars.lean`: the variables and their pointwise rates.
- `lean-pressure/QS/Lib/PressureRowModel.lean`: the model, the evaluation, the generic lifting and `coeff_D`.
- `lean-pressure/QS/Lib/PressureRowModelRows.lean`: the rows at points, vanishing, the remaining obligation
  stated, and the end-to-end consumers.
- `lean-pressure/QS/Lib/PressureRowModelPhysical.lean`: existence through 19's stub.
- `lean-pressure/QS/Tests/PressureRowModelControls.lean`: non-vacuity and δ = d/dl.
- `swarm/M201/dict_check.py`, `dict_check.txt`, `axioms.txt`, `check_run.txt`, `NOTES.md`.
