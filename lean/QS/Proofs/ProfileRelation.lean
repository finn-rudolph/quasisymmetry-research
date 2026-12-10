module

public import QS.Statements.ProfileRelation
import QS.Proofs.VacuumVolume
import QS.Proofs.ProfilePartials
import QS.Proofs.GenuineRows_witness_levels
import Mathlib.Analysis.Calculus.ContDiff.RCLike
import Mathlib.Analysis.Calculus.InverseFunctionTheorem.FDeriv
import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! The derivative of the scalar volume along the field in Cartesian and profile coordinates. -/

public section

namespace QS

open Filter
open scoped ContDiff Topology

private theorem fderiv_profile_comp {B : E3 → E3} {x : E3} {f : E3 → ℝ} {k : ℝ × ℝ → ℝ}
    (hF : DifferentiableAt ℝ (fieldF B) x) (hG : DifferentiableAt ℝ (fieldG B) x)
    (hk : DifferentiableAt ℝ k (fieldF B x, fieldG B x))
    (he : f =ᶠ[𝓝 x] fun y => k (fieldF B y, fieldG B y)) (v : E3) :
    fderiv ℝ f x v = fderiv ℝ k (fieldF B x, fieldG B x)
      (fderiv ℝ (fieldF B) x v, fderiv ℝ (fieldG B) x v) := by
  have hd := hk.hasFDerivAt.comp x (hF.hasFDerivAt.prodMk hG.hasFDerivAt)
  rw [(hd.congr_of_eventuallyEq he).fderiv]
  rfl

private theorem profileDefect_at_field {N U : Set E3} {B : E3 → E3} {σ : ℝ → E3} {I : Set ℝ}
    {h w : ℝ × ℝ → ℝ} (hv : IsVacuumArc N B σ I) (hp : IsProfile B U h w)
    {x : E3} (hN : x ∈ N) (hU : x ∈ U)
    (dh : DifferentiableAt ℝ h (fieldF B x, fieldG B x))
    (dw : DifferentiableAt ℝ w (fieldF B x, fieldG B x)) :
    profileDefect h w (fieldF B x, fieldG B x) = 0 := by
  let p := (fieldF B x, fieldG B x)
  have hn := hv.isOpen.mem_nhds hN
  have dF := (hv.contDiffOn_F.contDiffAt hn).differentiableAt (by simp)
  have dG := (hv.contDiffOn_G.contDiffAt hn).differentiableAt (by simp)
  have dH := fderiv_profile_comp dF dG dh
    (eventuallyEq_of_mem (hp.isOpen.mem_nhds hU) hp.H_eq)
  have dW := fderiv_profile_comp dF dG dw
    (eventuallyEq_of_mem (hp.isOpen.mem_nhds hU) hp.W_eq) (B x)
  change fieldDeriv B (fieldW B) x = fderiv ℝ w p (fieldG B x, fieldH B x) at dW
  let V := cross (B x) (gradient (fieldF B) x)
  have hFv : fderiv ℝ (fieldF B) x V = 0 := by
    rw [← inner_gradient_left]
    exact inner_cross_repeat_right _ _
  have hGv : fderiv ℝ (fieldG B) x V = fieldW B x :=
    inner_gradient_left.symm.trans (cross_inner_cyclic_right _ _ _).symm
  have ht := hv.fieldDeriv_W hN
  rw [cross_inner_cyclic_right, inner_gradient_left, dH V, hFv, hGv, fderiv_apply_partialFG] at ht
  rw [dW, hp.H_eq x hU, fderiv_apply_partialFG] at ht
  change fieldG B x * partialFG w 1 0 p + h p * partialFG w 0 1 p =
    0 * partialFG h 1 0 p + fieldW B x * partialFG h 0 1 p at ht
  rw [hp.W_eq x hU, zero_mul, zero_add] at ht
  have hw : w p ≠ 0 := (hp.W_eq x hU) ▸ hp.W_ne_zero x hU
  change partialFG h 0 1 p - fieldG B x * partialFG (logProfile w) 1 0 p -
    h p * partialFG (logProfile w) 0 1 p = 0
  rw [partialFG_one_zero, partialFG_zero_one (logProfile w),
    fderiv_logProfile_apply dw hp.w_ne_zero hw, fderiv_logProfile_apply dw hp.w_ne_zero hw,
    ← partialFG_one_zero, ← partialFG_zero_one]
  dsimp [p] at ht hw ⊢
  field_simp [hw]
  linear_combination -ht

/-- The defect vanishes on a whole neighbourhood in the profile plane. -/
theorem profileDefect_eventually_zero {N U : Set E3} {B : E3 → E3} {σ : ℝ → E3} {I : Set ℝ}
    {h w : ℝ × ℝ → ℝ} (hv : IsVacuumArc N B σ I) (hI : IsOpen I) (hp : IsProfile B U h w)
    {s : ℝ} (hs : s ∈ I) (hU : σ s ∈ U) : profileDefect h w =ᶠ[𝓝 (1, 0)] fun _ => 0 := by
  let P := fun x => (fieldF B x, fieldG B x)
  have hP : P (σ s) = (1, 0) := Prod.ext (hv.fieldF_axis hs) (hv.fieldG_axis hI hs)
  have hn := hv.isOpen.mem_nhds (hv.image_subset ⟨s, hs, rfl⟩)
  have hd := ((hv.contDiffOn_F.contDiffAt hn).hasStrictFDerivAt_fderiv (by simp)).prodMk
    ((hv.contDiffOn_G.contDiffAt hn).hasStrictFDerivAt_fderiv (by simp))
  have hmap : map P (𝓝 (σ s)) = 𝓝 (1, 0) :=
    (hd.map_nhds_eq_of_surj (LinearMap.range_eq_top.mpr (fieldFG_deriv_surjective (hp.W_ne_zero _ hU)))).trans
      (congrArg nhds hP)
  have diffNear (k : ℝ × ℝ → ℝ) (hk : ContDiffAt ℝ ∞ k (1, 0)) :
      ∀ᶠ x in 𝓝 (σ s), DifferentiableAt ℝ k (P x) := by
    have he := (hk.of_le (show 1 ≤ (∞ : WithTop ℕ∞) by simp)).eventually (by simp)
    rw [← hmap, eventually_map] at he
    exact he.mono fun x hx => hx.differentiableAt one_ne_zero
  rw [Filter.EventuallyEq, ← hmap, eventually_map]
  filter_upwards [hn, hp.isOpen.mem_nhds hU, diffNear h hp.contDiffAt_h, diffNear w hp.contDiffAt_w]
    with x hx hu dh dw
  exact profileDefect_at_field hv hp hx hu dh dw

theorem ProfileRelation.proof : ProfileRelation := by
  intro N B σ a b hv hab U h w hp hU
  obtain ⟨s, hs⟩ := Set.nonempty_Ioo.mpr hab
  exact ⟨hp.contDiffAt_h, hp.contDiffAt_w, hp.w_ne_zero,
    partialFG_eq_zero_of_eventually (profileDefect_eventually_zero hv isOpen_Ioo hp hs (hU ⟨s, hs, rfl⟩))⟩

end QS
