module

public import QS.Defs.Frames
import QS.Lib.GradientCross
import QS.Proofs.Endgame_of_inputs
import QS.Proofs.VacuumGradient
import QS.Proofs.N_witness_lemmas
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module
import Mathlib.Tactic.Ring

/-! Construction of a parallel normal frame on the parameter line by integrating the angular
velocity of a smooth orthonormal normal frame. No periodicity of the transported frame is needed. -/

public section

namespace QS

open scoped ContDiff
open NWitness

private theorem deriv_inner_const {f g : ℝ → E3} (hf : Differentiable ℝ f) (hg : Differentiable ℝ g)
    {c : ℝ} (h : ∀ t, inner ℝ (f t) (g t) = c) (s : ℝ) :
    inner ℝ (deriv f s) (g s) + inner ℝ (f s) (deriv g s) = 0 := by
  have he : (fun t => inner ℝ (f t) (g t)) = fun _ => c := funext h
  have hd := (hf s).hasDerivAt.inner ℝ (hg s).hasDerivAt
  rw [he] at hd
  simpa only [add_comm] using hd.unique (hasDerivAt_const s c)

private theorem deriv_inner_self_zero {f : ℝ → E3} (hf : Differentiable ℝ f)
    (hn : ∀ t, ‖f t‖ = 1) (s : ℝ) : inner ℝ (deriv f s) (f s) = 0 := by
  have h := deriv_inner_const hf hf (c := 1) (fun t => by rw [real_inner_self_eq_norm_sq, hn, one_pow]) s
  rw [real_inner_comm (deriv f s) (f s)] at h
  linarith

private theorem norm_cross_of_orthonormal {a b : E3} (ha : ‖a‖ = 1) (hb : ‖b‖ = 1)
    (hab : inner ℝ a b = 0) : ‖cross a b‖ = 1 := by
  have eqn := inner_cross_cross a b a b
  rw [hab, zero_mul, sub_zero, real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq,
    real_inner_self_eq_norm_sq, ha, hb] at eqn
  nlinarith [norm_nonneg (cross a b)]

private theorem cross_rotate {a b : E3} (ha : ‖a‖ = 1) (hab : inner ℝ a b = 0) (c s : ℝ) :
    cross a (c • b - s • cross a b) = s • b + c • cross a b := by
  have e : cross a (cross a b) = inner ℝ a b • a - inner ℝ a a • b := by
    ext i
    simp only [inner_eq]
    fin_cases i <;> simp [cross_eq] <;> ring
  rw [hab, real_inner_self_eq_norm_sq, ha] at e
  have f : cross a (c • b - s • cross a b) = c • cross a b - s • cross a (cross a b) := by
    ext i
    fin_cases i <;> simp [cross_eq] <;> ring
  rw [f,e]
  simp [add_comm]

/-- Given any smooth unit normal along a smooth unit tangent, rotating the normal plane by
minus its integrated spin eliminates the two normal components of its transport equation. -/
theorem exists_bishopFrame_of_unit_normal {σ n : ℝ → E3} (hT : ContDiff ℝ ∞ (deriv σ))
    (hn : ContDiff ℝ ∞ n) (hunit : ∀ t, ‖deriv σ t‖ = 1) (hnunit : ∀ t, ‖n t‖ = 1)
    (hTn : ∀ t, inner ℝ (deriv σ t) (n t) = 0) :
    ∃ e₁ e₂, IsBishopFrameOn σ e₁ e₂ Set.univ := by
  let T := deriv σ
  let m := fun t => cross (T t) (n t)
  have hm : ContDiff ℝ ∞ m := contDiff_iff_contDiffAt.mpr (fun _ => contDiffAt_cross hT.contDiffAt hn.contDiffAt)
  have hmnorm (t : ℝ) : ‖m t‖ = 1 := norm_cross_of_orthonormal (hunit t) (hnunit t) (hTn t)
  have hTm (t : ℝ) : inner ℝ (T t) (m t) = 0 := inner_cross_self_left _ _
  have hnm (t : ℝ) : inner ℝ (n t) (m t) = 0 := inner_cross_repeat_right _ _
  have hdT : Differentiable ℝ T := hT.differentiable (by simp)
  have hdn := hn.differentiable (by simp)
  have hdm := hm.differentiable (by simp)
  let q := fun t => inner ℝ (deriv n t) (m t)
  have hq : Continuous q := ((contDiff_infty_iff_deriv.mp hn).2.continuous).inner hm.continuous
  let θ := fun t : ℝ => ∫ r in (0 : ℝ)..t, q r
  have hθ (t : ℝ) : HasDerivAt θ (q t) t := (hq.integral_hasStrictDerivAt 0 t).hasDerivAt
  let c := fun t => Real.cos (θ t)
  let s := fun t => Real.sin (θ t)
  let e₁ := fun t => c t • n t - s t • m t
  let e₂ := fun t => s t • n t + c t • m t
  have dn (t : ℝ) : deriv n t = -(inner ℝ (deriv T t) (n t)) • T t + q t • m t := by
    have h := deriv_inner_const hdT hdn hTn t
    have he : inner ℝ (deriv n t) (T t) = -inner ℝ (deriv T t) (n t) := by rw [real_inner_comm]; linarith
    have hx := eq_frame_expansion (hunit t) (hnunit t) (hTn t) (deriv n t)
    simpa [T, m, q, he, deriv_inner_self_zero hdn hnunit t] using hx
  have dm (t : ℝ) : deriv m t = -(inner ℝ (deriv T t) (m t)) • T t - q t • n t := by
    have h := deriv_inner_const hdT hdm hTm t
    have h' := deriv_inner_const hdn hdm hnm t
    have he : inner ℝ (deriv m t) (T t) = -inner ℝ (deriv T t) (m t) := by rw [real_inner_comm]; linarith
    have he' : inner ℝ (deriv m t) (n t) = -q t := by rw [real_inner_comm]; dsimp [q]; linarith
    have hx := eq_frame_expansion (hunit t) (hnunit t) (hTn t) (deriv m t)
    change deriv m t = inner ℝ (deriv m t) (T t) • T t + inner ℝ (deriv m t) (n t) • n t +
      inner ℝ (deriv m t) (m t) • m t at hx
    simpa only [he, he', deriv_inner_self_zero hdm hmnorm t, zero_smul, add_zero, neg_smul, sub_eq_add_neg] using hx
  refine ⟨e₁,e₂,fun t _ => hunit t,fun t _ => hdT t,?_,?_,?_,?_,?_⟩
  · intro t _
    have H : inner ℝ (e₁ t) (e₁ t) = 1 := by
      have hmn := (real_inner_comm (n t) (m t)).trans (hnm t)
      simp only [e₁, inner_sub_left, inner_sub_right, real_inner_smul_left, real_inner_smul_right,
        hnm t, hmn]
      simp only [real_inner_self_eq_norm_sq, hnunit t, hmnorm t, c, s]
      nlinarith [Real.sin_sq_add_cos_sq (θ t)]
    rw [real_inner_self_eq_norm_sq] at H
    nlinarith [norm_nonneg (e₁ t)]
  · intro t _
    simp [e₁, inner_sub_right, real_inner_smul_right, hTn t, hTm t, T]
  · intro t _
    exact (cross_rotate (hunit t) (hTn t) (c t) (s t)).symm
  · intro t _
    have h := (((hθ t).cos.smul (hdn t).hasDerivAt).sub ((hθ t).sin.smul (hdm t).hasDerivAt))
    change HasDerivAt e₁ (c t • deriv n t + (-s t * q t) • n t -
      (s t • deriv m t + (c t * q t) • m t)) t at h
    rw [dn, dm] at h
    convert h using 1
    simp only [e₁, inner_sub_right, real_inner_smul_right]
    dsimp only [T]
    module
  · intro t _
    have h := (((hθ t).sin.smul (hdn t).hasDerivAt).add ((hθ t).cos.smul (hdm t).hasDerivAt))
    change HasDerivAt e₂ (s t • deriv n t + (c t * q t) • n t +
      (c t • deriv m t + (-s t * q t) • m t)) t at h
    rw [dn, dm] at h
    convert h using 1
    simp only [e₂, inner_add_right, real_inner_smul_right]
    dsimp only [T]
    module

/-- A smooth unit-speed curve with nonvanishing curvature has a Bishop frame on all of ℝ.
The normalized acceleration supplies the initial normal field. -/
theorem exists_bishopFrame_of_acceleration_ne_zero {σ : ℝ → E3} (hσ : ContDiff ℝ ∞ σ)
    (hunit : ∀ t, ‖deriv σ t‖ = 1) (ha : ∀ t, deriv (deriv σ) t ≠ 0) :
    ∃ e₁ e₂, IsBishopFrameOn σ e₁ e₂ Set.univ := by
  have hT := (contDiff_infty_iff_deriv.mp hσ).2
  have hA := (contDiff_infty_iff_deriv.mp hT).2
  let n := fun t => ‖deriv (deriv σ) t‖⁻¹ • deriv (deriv σ) t
  have hn : ContDiff ℝ ∞ n := contDiff_iff_contDiffAt.mpr fun t =>
    ((hA.contDiffAt.norm ℝ (ha t)).inv (norm_ne_zero_iff.mpr (ha t))).smul hA.contDiffAt
  apply exists_bishopFrame_of_unit_normal (n := n) hT hn hunit
  · intro t
    simp [n, norm_smul, ha t]
  · intro t
    rw [real_inner_smul_right, real_inner_comm]
    simp [deriv_inner_self_zero (hT.differentiable (by simp)) hunit t]

end QS
