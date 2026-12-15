module

public import QS.Proofs.ZeroJoinEstimates
import QS.Lib.FrenetCross
import QS.Lib.Vector3
import QS.Proofs.PropagateFlow
import QS.Proofs.ZeroJoinSlab
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic

/-! Lane M250, companion 34 (`statements/ZeroPairingJoin.md`). The rotation average `ψ` of the
primitive is close to `Ψ`, X155/continuation §1: "Since `DΨ = -v · ∇Ψ`, angular integration
bounds `Ψ - ψ` as in (1)". Order zero: along the rotation orbit
`d/du Ψ(T_u x) = ∇Ψ · R = -∇Ψ · v` (as `∇Ψ = B × K ⊥ K`), so
`|Ψ - ψ| ≤ 2π sup |∇Ψ| sup |v|` over the orbit. An input of the reference `B_*` of the open
`zeroJoin_fixed_mode`; not used by the proof of 34. -/

public section

namespace QS

open Set Real

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}

/-- Along the rotation orbit, `d/du Ψ(T_u x) = -⟨∇Ψ, v⟩(T_u x)`. -/
theorem ZeroJoinSetting.hasDerivAt_primitive_rotate
    (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) {x : E3} {u : ℝ}
    (hu : rotatePoint o e u x ∈ V) :
    HasDerivAt (fun t => Ψ (rotatePoint o e t x))
      (-inner ℝ (gradient Ψ (rotatePoint o e u x))
        ((K - rotationField o e) (rotatePoint o e u x))) u := by
  set y := rotatePoint o e u x
  have hΨd : DifferentiableAt ℝ Ψ y :=
    (h.action.primitive.smooth.contDiffAt (h.band.label.isOpen.mem_nhds hu)).differentiableAt
      (by simp)
  have hc := hΨd.hasFDerivAt.comp_hasDerivAt u (hasDerivAt_rotatePoint h.unit x u)
  refine hc.congr_deriv ?_
  have hK : inner ℝ (gradient Ψ y) (K y) = 0 := by
    rw [h.action.primitive.gradient_eq y hu]; exact inner_cross_self_right _ _
  rw [fderiv_eq_inner_gradient, Pi.sub_apply, inner_sub_right, hK]
  ring

/-- **`|Ψ - ψ| ≤ 2π G F`** with `G` bounding `|∇Ψ|` and `F` bounding `|v|` on the orbit. -/
theorem ZeroJoinSetting.abs_sub_orbitMean_le (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀)
    {x : E3} (horb : ∀ u, rotatePoint o e u x ∈ V) {G F : ℝ}
    (hG : ∀ u, ‖gradient Ψ (rotatePoint o e u x)‖ ≤ G)
    (hF : ∀ u, ‖(K - rotationField o e) (rotatePoint o e u x)‖ ≤ F) :
    |Ψ x - orbitMean o e Ψ x| ≤ 2 * π * (G * F) := by
  have hd := fun u => h.hasDerivAt_primitive_rotate (horb u)
  have hbound : ∀ u, ‖-inner ℝ (gradient Ψ (rotatePoint o e u x))
      ((K - rotationField o e) (rotatePoint o e u x))‖ ≤ G * F := by
    intro u
    rw [norm_neg, Real.norm_eq_abs]
    exact (abs_real_inner_le_norm _ _).trans
      (mul_le_mul (hG u) (hF u) (norm_nonneg _) ((norm_nonneg _).trans (hG u)))
  have hGF : 0 ≤ G * F := (norm_nonneg _).trans (hbound 0)
  -- `|Ψ(T_u x) - Ψ(x)| ≤ G F u` on `[0, 2π]`
  have hseg : ∀ u ∈ Icc 0 (2 * π), ‖Ψ (rotatePoint o e u x) - Ψ x‖ ≤ G * F * (2 * π) := by
    intro u hu
    have hmv := norm_image_sub_le_of_norm_deriv_le_segment' (a := 0) (b := 2 * π)
      (f := fun t => Ψ (rotatePoint o e t x)) (C := G * F)
      (fun t _ => (hd t).hasDerivWithinAt) (fun t _ => hbound t) u hu
    simp only [rotatePoint_zero] at hmv
    exact hmv.trans (mul_le_mul_of_nonneg_left (by linarith [hu.1, hu.2]) hGF)
  have hcont : Continuous fun t => Ψ (rotatePoint o e t x) :=
    continuous_iff_continuousAt.2 fun t => (hd t).continuousAt
  have hmean : Ψ x - orbitMean o e Ψ x =
      (2 * π)⁻¹ * ∫ u in (0 : ℝ)..2 * π, (Ψ x - Ψ (rotatePoint o e u x)) := by
    rw [intervalIntegral.integral_sub intervalIntegrable_const (hcont.intervalIntegrable _ _),
      intervalIntegral.integral_const, orbitMean, smul_eq_mul, sub_zero, mul_sub,
      ← mul_assoc, inv_mul_cancel₀ two_pi_pos.ne', one_mul]
  rw [hmean, abs_mul, abs_of_pos (inv_pos.2 two_pi_pos)]
  have hint := intervalIntegral.norm_integral_le_of_norm_le_const (a := 0) (b := 2 * π)
    (C := G * F * (2 * π)) (f := fun u => Ψ x - Ψ (rotatePoint o e u x)) fun u hu => by
      rw [uIoc_of_le two_pi_pos.le] at hu
      rw [norm_sub_rev]
      exact hseg u (Ioc_subset_Icc_self hu)
  rw [sub_zero, abs_of_pos two_pi_pos, Real.norm_eq_abs] at hint
  calc (2 * π)⁻¹ * |∫ u in (0 : ℝ)..2 * π, (Ψ x - Ψ (rotatePoint o e u x))|
      ≤ (2 * π)⁻¹ * (G * F * (2 * π) * (2 * π)) :=
        mul_le_mul_of_nonneg_left hint (inv_nonneg.2 two_pi_pos.le)
    _ = 2 * π * (G * F) := by field_simp

end QS
