module

public import QS.Lib.PressureRowModel
public import QS.Lib.RowLiftRowC
public import QS.Lib.RowLiftRowM
public import QS.Lib.RowLiftRowN
import QS.Lib.CertSum
import Mathlib.Tactic.LinearCombination

/-! M201. The reduced-row theorems of M190/M200 applied to the model of `PressureRowModel`, as a downstream
caller uses them.

* `row_C_at`, `row_M_at`, `row_N_at`: M190's three certified differential combinations, read at a point
  `l ∈ J` of the arclength set. Every `δ` becomes an arclength derivative `deriv` of the evaluated input
  row, every variable its value in `PressureRowModelVars`.
* `C_of_inputs`, `M_of_inputs`, `N_of_inputs`, `reduced_of_inputs`: vanishing on `J` of the input rows
  gives vanishing of the reduced rows on `J` (Q₂, C₃₂ ⇒ C; Q₂, C₃₂, Q₃ ⇒ M; Q₂, C, M, C₄₃ ⇒ N). The target
  multiplier of each row is `-1`, and `δ 0 = 0`, so no derivative of a vanishing row needs a separate
  argument.

The hypotheses on the data are those of the model (`RegularOn J`, `RatesOn J`); the input rows enter only
through `inputValue`. Identifying `inputValue d jet_Q2_0` etc. with `3 Q₂, 24 C₃₂, 12 Q₃, 360 C₄₃` of the
frozen recursion is the second, still open, obligation of M190 §2. -/

@[expose] public section

namespace QS.PressureRowModel

open QS QS.Cert QS.RowLift

noncomputable section

variable {d : PressureData} {J : Set ℝ}

/-- Row `C` of M190 at a point of `J`. -/
theorem row_C_at (h : d.RegularOn J) (hR : d.RatesOn J) {l : ℝ} (hl : l ∈ J) :
    inputValue d mult_C_0 l * inputValue d jet_C32_0 l +
      inputValue d mult_C_1 l * inputValue d jet_Q2_0 l +
      inputValue d mult_C_2 l * deriv (inputValue d jet_Q2_0) l +
      inputValue d mult_C_3 l * deriv (deriv (inputValue d jet_Q2_0)) l +
      inputValue d mult_C_4 l * inputValue d jet_C_0 l = 0 := by
  have e := congrArg (ev ⟨l, hl⟩) (row_C_model (point d J) (δ h.isOpen) (model_of_ratesOn h hR))
  have q1 := ev_δ_of h.isOpen (ev_eval_point h jet_Q2_0)
  have q2 := ev_δ_of h.isOpen q1
  simp only [map_add, map_mul, map_zero, q1, q2, ev_eval_point h] at e
  exact e

/-- Row `M` of M190 at a point of `J`. -/
theorem row_M_at (h : d.RegularOn J) (hR : d.RatesOn J) {l : ℝ} (hl : l ∈ J) :
    inputValue d mult_M_0 l * inputValue d jet_Q3_0 l +
      inputValue d mult_M_1 l * inputValue d jet_C32_0 l +
      inputValue d mult_M_2 l * deriv (inputValue d jet_C32_0) l +
      inputValue d mult_M_3 l * inputValue d jet_Q2_0 l +
      inputValue d mult_M_4 l * deriv (inputValue d jet_Q2_0) l +
      inputValue d mult_M_5 l * deriv (deriv (inputValue d jet_Q2_0)) l +
      inputValue d mult_M_6 l * inputValue d jet_M_0 l = 0 := by
  have e := congrArg (ev ⟨l, hl⟩) (row_M_model (point d J) (δ h.isOpen) (model_of_ratesOn h hR))
  have q1 := ev_δ_of h.isOpen (ev_eval_point h jet_Q2_0)
  have q2 := ev_δ_of h.isOpen q1
  have c1 := ev_δ_of h.isOpen (ev_eval_point h jet_C32_0)
  simp only [map_add, map_mul, map_zero, q1, q2, c1, ev_eval_point h] at e
  exact e

/-- Row `N` of M190 at a point of `J`. -/
theorem row_N_at (h : d.RegularOn J) (hR : d.RatesOn J) {l : ℝ} (hl : l ∈ J) :
    inputValue d mult_N_0 l * inputValue d jet_C43_0 l +
      inputValue d mult_N_1 l * deriv (deriv (deriv (deriv (inputValue d jet_Q2_0)))) l +
      inputValue d mult_N_2 l * deriv (deriv (deriv (inputValue d jet_Q2_0))) l +
      inputValue d mult_N_3 l * deriv (deriv (inputValue d jet_Q2_0)) l +
      inputValue d mult_N_4 l * deriv (inputValue d jet_Q2_0) l +
      inputValue d mult_N_5 l * inputValue d jet_Q2_0 l +
      inputValue d mult_N_6 l * deriv (deriv (deriv (inputValue d jet_Q2_0))) l +
      inputValue d mult_N_7 l * deriv (deriv (inputValue d jet_Q2_0)) l +
      inputValue d mult_N_8 l * deriv (inputValue d jet_Q2_0) l +
      inputValue d mult_N_9 l * inputValue d jet_Q2_0 l +
      inputValue d mult_N_10 l * deriv (inputValue d jet_C_0) l +
      inputValue d mult_N_11 l * inputValue d jet_Q2_0 l +
      inputValue d mult_N_12 l * inputValue d jet_C_0 l +
      inputValue d mult_N_13 l * deriv (inputValue d jet_Q2_0) l +
      inputValue d mult_N_14 l * deriv (deriv (inputValue d jet_Q2_0)) l +
      inputValue d mult_N_15 l * deriv (deriv (inputValue d jet_C_0)) l +
      inputValue d mult_N_16 l * deriv (deriv (deriv (inputValue d jet_Q2_0))) l +
      inputValue d mult_N_17 l * inputValue d jet_Q2_0 l +
      inputValue d mult_N_18 l * deriv (inputValue d jet_Q2_0) l +
      inputValue d mult_N_19 l * deriv (deriv (inputValue d jet_Q2_0)) l +
      inputValue d mult_N_20 l * deriv (deriv (deriv (inputValue d jet_Q2_0))) l +
      inputValue d mult_N_21 l * inputValue d jet_Q2_0 l +
      inputValue d mult_N_22 l * deriv (inputValue d jet_Q2_0) l +
      inputValue d mult_N_23 l * deriv (deriv (inputValue d jet_Q2_0)) l +
      inputValue d mult_N_24 l * deriv (inputValue d jet_M_0) l +
      inputValue d mult_N_25 l * inputValue d jet_M_0 l +
      inputValue d mult_N_26 l * inputValue d jet_C_0 l +
      inputValue d mult_N_27 l * deriv (inputValue d jet_C_0) l +
      inputValue d mult_N_28 l * inputValue d jet_N_0 l = 0 := by
  have e := congrArg (ev ⟨l, hl⟩) (row_N_model (point d J) (δ h.isOpen) (model_of_ratesOn h hR))
  have q1 := ev_δ_of h.isOpen (ev_eval_point h jet_Q2_0)
  have q2 := ev_δ_of h.isOpen q1
  have q3 := ev_δ_of h.isOpen q2
  have q4 := ev_δ_of h.isOpen q3
  have c1 := ev_δ_of h.isOpen (ev_eval_point h jet_C_0)
  have c2 := ev_δ_of h.isOpen c1
  have m1 := ev_δ_of h.isOpen (ev_eval_point h jet_M_0)
  simp only [map_add, map_mul, map_zero, q1, q2, q3, q4, c1, c2, m1, ev_eval_point h] at e
  exact e

/-! ### Vanishing of the reduced rows -/

/-- The target multiplier `[(-1, 0)]` of the three rows evaluates to `-1` in any ring. -/
theorem eval_target {A : Type*} [CommRing A] (x : ℕ → A) : eval x [(Int.negSucc 0, 0)] = -1 := by
  simp [eval, mono]

theorem eval_mult_C_4 {A : Type*} [CommRing A] (x : ℕ → A) : eval x mult_C_4 = -1 := eval_target x
theorem eval_mult_M_6 {A : Type*} [CommRing A] (x : ℕ → A) : eval x mult_M_6 = -1 := eval_target x
theorem eval_mult_N_28 {A : Type*} [CommRing A] (x : ℕ → A) : eval x mult_N_28 = -1 := eval_target x

/-- Q₂ and C₃₂ vanish on `J` ⇒ the reduced row `C` vanishes on `J`. -/
theorem C_of_inputs (h : d.RegularOn J) (hR : d.RatesOn J)
    (hQ2 : ∀ l ∈ J, inputValue d jet_Q2_0 l = 0) (hC32 : ∀ l ∈ J, inputValue d jet_C32_0 l = 0) :
    ∀ l ∈ J, inputValue d jet_C_0 l = 0 := by
  apply inputValue_eq_zero h
  have e := row_C_model (point d J) (δ h.isOpen) (model_of_ratesOn h hR)
  rw [eval_point_eq_zero h hQ2, eval_point_eq_zero h hC32, eval_mult_C_4] at e
  simp only [map_zero, mul_zero, zero_add] at e
  linear_combination -e

/-- Q₂, C₃₂ and Q₃ vanish on `J` ⇒ the reduced row `M` vanishes on `J`. -/
theorem M_of_inputs (h : d.RegularOn J) (hR : d.RatesOn J)
    (hQ2 : ∀ l ∈ J, inputValue d jet_Q2_0 l = 0) (hC32 : ∀ l ∈ J, inputValue d jet_C32_0 l = 0)
    (hQ3 : ∀ l ∈ J, inputValue d jet_Q3_0 l = 0) :
    ∀ l ∈ J, inputValue d jet_M_0 l = 0 := by
  apply inputValue_eq_zero h
  have e := row_M_model (point d J) (δ h.isOpen) (model_of_ratesOn h hR)
  rw [eval_point_eq_zero h hQ2, eval_point_eq_zero h hC32, eval_point_eq_zero h hQ3,
    eval_mult_M_6] at e
  simp only [map_zero, mul_zero, zero_add] at e
  linear_combination -e

/-- Q₂, C, M and C₄₃ vanish on `J` ⇒ the reduced row `N` vanishes on `J`. -/
theorem N_of_inputs (h : d.RegularOn J) (hR : d.RatesOn J)
    (hQ2 : ∀ l ∈ J, inputValue d jet_Q2_0 l = 0) (hC : ∀ l ∈ J, inputValue d jet_C_0 l = 0)
    (hM : ∀ l ∈ J, inputValue d jet_M_0 l = 0) (hC43 : ∀ l ∈ J, inputValue d jet_C43_0 l = 0) :
    ∀ l ∈ J, inputValue d jet_N_0 l = 0 := by
  apply inputValue_eq_zero h
  have e := row_N_model (point d J) (δ h.isOpen) (model_of_ratesOn h hR)
  rw [eval_point_eq_zero h hQ2, eval_point_eq_zero h hC, eval_point_eq_zero h hM,
    eval_point_eq_zero h hC43, eval_mult_N_28] at e
  simp only [map_zero, mul_zero, zero_add] at e
  linear_combination -e

/-- **The chain of M190 on smooth data.** If the four input rows vanish on `J`, so do the three reduced
rows. -/
theorem reduced_of_inputs (h : d.RegularOn J) (hR : d.RatesOn J)
    (hQ2 : ∀ l ∈ J, inputValue d jet_Q2_0 l = 0) (hC32 : ∀ l ∈ J, inputValue d jet_C32_0 l = 0)
    (hQ3 : ∀ l ∈ J, inputValue d jet_Q3_0 l = 0) (hC43 : ∀ l ∈ J, inputValue d jet_C43_0 l = 0) :
    (∀ l ∈ J, inputValue d jet_C_0 l = 0) ∧ (∀ l ∈ J, inputValue d jet_M_0 l = 0) ∧
      ∀ l ∈ J, inputValue d jet_N_0 l = 0 := by
  have hC := C_of_inputs h hR hQ2 hC32
  have hM := M_of_inputs h hR hQ2 hC32 hQ3
  exact ⟨hC, hM, N_of_inputs h hR hQ2 hC hM hC43⟩

end

end QS.PressureRowModel
