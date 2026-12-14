module

import QS.Lib.PressureRowModel
import QS.Lib.PressureRowModelRows
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.NormNum

/-! M201. Controls for the model of `QS.Lib.PressureRowModel`.

* Non-vacuity: the data of the increment witness of statements/PressureRows.md (`g = 1`, `n = -1`, `k = 1`,
  `τ = σ = 0`, `I₂ = -1`, zero shear and pressure jets, every pair `(cos (m l), -sin (m l))`) are regular
  on ℝ and satisfy Riccati, so they give a `QS.RowLift.Model`, and every row theorem applies to them.
* The derivation is the derivative: `δ` sends `sin` to `cos` and `l ↦ l²` to `l ↦ 2 l` on `(0, 1)`.
* The pilot variables at this data: `k = 1`, `ki = 1`, `x = 0`, `T0 = Y_c = 0`, `P0 = p_d = 0`. -/

namespace QS.PressureRowModel.Controls

open QS QS.RowLift
open scoped ContDiff

/-- Every pair rotates at rate `m n = -m`. -/
noncomputable def pairs : TransportPairs where
  a _ m l := Real.cos (m * l)
  b _ m l := -Real.sin (m * l)

/-- The increment witness of 19 (without its pressure, which is zero). -/
noncomputable def data : PressureData where
  profiles :=
    { b := fun _ _ => 0, g := 1, n := -1, I₂ := -1, I₄ := 0, I₆ := 0, j₂ := 0, j₄ := 0,
      pp := 0, pp2 := 0, pp4 := 0 }
  k := fun _ => 1
  τ := fun _ => 0
  σ := fun _ => 0
  modes := pairs

theorem hasDerivAt_cos_mul (m l : ℝ) :
    HasDerivAt (fun t => Real.cos (m * t)) (-Real.sin (m * l) * m) l := by
  simpa using ((hasDerivAt_id l).const_mul m).cos

theorem hasDerivAt_sin_mul (m l : ℝ) :
    HasDerivAt (fun t => -Real.sin (m * t)) (-(Real.cos (m * l) * m)) l := by
  have h := (((hasDerivAt_id l).const_mul m).sin).neg
  simp only [id, mul_one] at h
  exact h

theorem data_regular : data.RegularOn Set.univ where
  isOpen := isOpen_univ
  transverse := by norm_num [data]
  positive := fun _ _ => by norm_num [data]
  curvature := contDiffOn_const
  torsion := contDiffOn_const
  tilt := contDiffOn_const
  modes := fun j m _ _ =>
    ⟨(Real.contDiff_cos.comp (contDiff_const.mul contDiff_id)).contDiffOn,
      (Real.contDiff_sin.comp (contDiff_const.mul contDiff_id)).neg.contDiffOn,
      fun l _ => by
        refine ⟨?_, ?_⟩
        · change deriv (fun t => Real.cos (m * t)) l = -(m : ℝ) * (-1) * -Real.sin (m * l)
          rw [(hasDerivAt_cos_mul m l).deriv]
          ring
        · change deriv (fun t => -Real.sin (m * t)) l = (m : ℝ) * (-1) * Real.cos (m * l)
          rw [(hasDerivAt_sin_mul m l).deriv]
          ring⟩

theorem data_riccati : data.RiccatiOn Set.univ := fun l _ => by
  simp only [data, PressureData.kSq, deriv_const]
  norm_num

/-- The witness data give a model of the pilot's derivation on ℝ. -/
theorem data_model : Model (point data Set.univ) (δ isOpen_univ) :=
  model_of_riccatiOn data_regular data_riccati

/-- The row theorems apply to it, as a downstream caller uses them (row `C` at `l = 0`). -/
example : inputValue data mult_C_0 0 * inputValue data jet_C32_0 0 +
      inputValue data mult_C_1 0 * inputValue data jet_Q2_0 0 +
      inputValue data mult_C_2 0 * deriv (inputValue data jet_Q2_0) 0 +
      inputValue data mult_C_3 0 * deriv (deriv (inputValue data jet_Q2_0)) 0 +
      inputValue data mult_C_4 0 * inputValue data jet_C_0 0 = 0 :=
  row_C_at data_regular (ratesOn_of_riccatiOn data_regular data_riccati) (Set.mem_univ 0)

example : (∀ l ∈ Set.univ, inputValue data jet_Q2_0 l = 0) →
    (∀ l ∈ Set.univ, inputValue data jet_C32_0 l = 0) →
    (∀ l ∈ Set.univ, inputValue data jet_Q3_0 l = 0) →
    (∀ l ∈ Set.univ, inputValue data jet_C43_0 l = 0) →
    ∀ l ∈ Set.univ, inputValue data jet_N_0 l = 0 := fun h1 h2 h3 h4 =>
  (reduced_of_inputs data_regular (ratesOn_of_riccatiOn data_regular data_riccati) h1 h2 h3 h4).2.2

/-- The pilot variables at the witness. -/
example (l : ℝ) : vars data 0 l = 1 ∧ vars data 1 l = 1 ∧ vars data 4 l = 0 ∧ vars data 5 l = 0 ∧
    vars data 12 l = 0 ∧ vars data 19 l = Real.cos l := by
  refine ⟨rfl, by simp [vars, data], by simp [vars, data, PressureData.x], ?_, ?_, ?_⟩
  · simp [vars, data, PressureData.pD, PressureData.x]
  · simp [vars, data, PressureData.Yc, PressureData.kSq]
  · simp [vars, data, pairs]

/-! ### The derivation is the derivative -/

example : δ isOpen_univ (lift Set.univ Real.sin) = lift Set.univ Real.cos := by
  rw [δ_lift isOpen_univ Real.contDiff_sin.contDiffOn, Real.deriv_sin]

/-- On an open interval, with a function that is not smooth outside it. -/
example : δ (isOpen_Ioo (a := (0 : ℝ)) (b := 1)) (lift (Set.Ioo 0 1) fun t => if t ≤ 0 then 0 else t ^ 2) =
    lift (Set.Ioo 0 1) fun t => 2 * t := by
  have hs : ContDiffOn ℝ ∞ (fun t : ℝ => t ^ 2) (Set.Ioo 0 1) := (contDiff_id.pow 2).contDiffOn
  have heq : Set.EqOn (fun t : ℝ => if t ≤ 0 then 0 else t ^ 2) (fun t => t ^ 2) (Set.Ioo 0 1) :=
    fun t ht => by simp [not_le.mpr ht.1]
  have hf : ContDiffOn ℝ ∞ (fun t : ℝ => if t ≤ 0 then 0 else t ^ 2) (Set.Ioo 0 1) :=
    hs.congr heq
  apply ext_ev
  intro l
  have h2 : ContDiffOn ℝ ∞ (fun t : ℝ => 2 * t) (Set.Ioo 0 1) :=
    (contDiff_const.mul contDiff_id).contDiffOn
  rw [ev_δ_of isOpen_Ioo (ev_lift hf), ev_lift h2]
  have hl : (l : ℝ) ∈ Set.Ioo 0 1 := l.2
  rw [Filter.EventuallyEq.deriv_eq (Filter.eventuallyEq_of_mem (isOpen_Ioo.mem_nhds hl) heq),
    (hasDerivAt_pow 2 (l : ℝ)).deriv]
  norm_num

end QS.PressureRowModel.Controls
