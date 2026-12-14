module

public import QS.Defs.Filling
import QS.Proofs.AxialStrengthLeaves
import QS.Proofs.AxialStrengthCurve
import QS.Lib.FrenetCross
import Mathlib.Analysis.Calculus.LagrangeMultipliers
import Mathlib.Analysis.Calculus.ContDiff.RCLike
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.InnerProductSpace.Continuous
import Mathlib.Topology.MetricSpace.ProperSpace

/-! Fields tangent to small leaves are tangent to the core (lane M203, companion 04).

`cross_field_eq_zero_of_tangent_leaves`: a field `Z`, continuous on the solid and tangent to
arbitrarily small leaves (`Z s = 0` on those leaves), is parallel to `B` on the core.

This replaces the flow argument of X162 §2 ("its flow moves a off the axis in a small fixed
time") by a maximum principle, and needs no flow of `Z`. Suppose `Z(x₀)` has a nonzero part `w`
orthogonal to `B(x₀)`. Take `φ(y) = ⟨w, y - x₀⟩ - M |y - x₀|²` on a small closed ball `D` where
`⟨Z, ∇φ⟩ > 0`. By the tangent cone of the axis (`axis_tangent_cone`), `φ < -M r²/2` on the part
of `∂D` near the core; small leaves miss the rest of `∂D` (`eventually_disjoint_inside`) and come
close to `x₀` (`exists_leaf_near`), where `φ > -M r²/2`. So `φ` restricted to a small tangent
leaf inside `D` has an interior maximum `y`. Lagrange multipliers at `y` give `∇φ ∥ ∇s`, hence
`⟨Z, ∇φ⟩ = 0` there, a contradiction. -/

public section

namespace QS

namespace Axial

open Set Filter Topology

open scoped ContDiff

variable {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}

/-- A field continuous on the solid and tangent to arbitrarily small leaves is parallel to `B`
on the core. -/
theorem cross_field_eq_zero_of_tangent_leaves (h : IsAngularFilling U Γ B p s I) {Z : E3 → E3}
    (hZ : ContinuousOn Z U)
    (htan : ∀ t₀ ∈ I, ∃ t ∈ I, t < t₀ ∧ ∀ x ∈ leaf (U \ Γ) s t, fderiv ℝ s x (Z x) = 0) :
    ∀ x ∈ Γ, cross (Z x) (B x) = 0 := by
  intro x₀ hx₀
  by_contra hne
  have hU : U ∈ 𝓝 x₀ := h.equilibrium.isOpen.mem_nhds (h.axis.1 hx₀)
  set b := B x₀ with hb_def
  have hb : b ≠ 0 := h.equilibrium.nonzero x₀ (h.axis.1 hx₀)
  have hbn : ‖b‖ ^ 2 ≠ 0 := pow_ne_zero 2 (norm_ne_zero_iff.2 hb)
  set Z₀ := Z x₀ with hZ₀_def
  set lam := inner ℝ Z₀ b / ‖b‖ ^ 2 with hlam_def
  set w := Z₀ - lam • b with hw_def
  have hwb : inner ℝ b w = 0 := by
    rw [hw_def, inner_sub_right, real_inner_smul_right, real_inner_self_eq_norm_sq,
      real_inner_comm, hlam_def, div_mul_cancel₀ _ hbn, sub_self]
  have hw : w ≠ 0 := by
    intro hw0
    apply hne
    rw [show Z₀ = lam • b from sub_eq_zero.1 hw0, cross_smul_left', cross_self_eq_zero,
      smul_zero]
  have hc₀ : inner ℝ Z₀ w = ‖w‖ ^ 2 := by
    have hZw : Z₀ = w + lam • b := by rw [hw_def]; abel
    conv_lhs => rw [hZw]
    rw [inner_add_left, real_inner_smul_left, hwb, mul_zero, add_zero,
      real_inner_self_eq_norm_sq]
  set c₀ := inner ℝ Z₀ w with hc₀_def
  have hc₀pos : 0 < c₀ := by rw [hc₀]; exact pow_pos (norm_pos_iff.2 hw) 2
  set Zmax := ‖Z₀‖ + 1 with hZmax_def
  have hZmax : 0 < Zmax := by positivity
  -- a ball where `⟨Z, w⟩ > c₀/2` and `|Z| < Zmax`
  have hZc : ContinuousAt Z x₀ := hZ.continuousAt hU
  have hev : ∀ᶠ y in 𝓝 x₀, y ∈ U ∧ c₀ / 2 < inner ℝ (Z y) w ∧ ‖Z y‖ < Zmax := by
    refine Filter.Eventually.and (show ∀ᶠ y in 𝓝 x₀, y ∈ U from hU) (Eventually.and ?_ ?_)
    · exact (hZc.inner continuousAt_const).eventually (lt_mem_nhds (half_lt_self hc₀pos))
    · exact hZc.norm.eventually (gt_mem_nhds (lt_add_one _))
  obtain ⟨ρ₀, hρ₀, hρ₀b⟩ := Metric.eventually_nhds_iff.1 hev
  -- the tangent cone of the core at `x₀` in the direction `w`
  set ε := c₀ / (32 * Zmax) with hε_def
  have hε : 0 < ε := by positivity
  obtain ⟨r₁, hr₁, hcone⟩ := axis_tangent_cone h.axis hx₀ hwb hε
  set r := min ρ₀ r₁ / 2 with hr_def
  have hr : 0 < r := by positivity
  have hrρ : r < ρ₀ := by
    have := min_le_left ρ₀ r₁; rw [hr_def]; linarith
  have hrr₁ : r < r₁ := by
    have := min_le_right ρ₀ r₁; rw [hr_def]; linarith
  set M := c₀ / (8 * r * Zmax) with hM_def
  have hM : 0 < M := by positivity
  have hMr : M * r ^ 2 / 2 = 2 * (ε * r) := by
    rw [hM_def, hε_def]; field_simp; ring
  have hMZ : 2 * M * r * Zmax = c₀ / 4 := by
    rw [hM_def]; field_simp; ring
  -- the part of the sphere where `φ` could be large misses the core
  set Kc := Metric.sphere x₀ r ∩ {y | M * r ^ 2 / 2 ≤ inner ℝ w (y - x₀)} with hKc_def
  have hKc : IsCompact Kc :=
    (isCompact_sphere x₀ r).inter_right
      (isClosed_le continuous_const (continuous_const.inner (continuous_id.sub continuous_const)))
  have hKcΓ : Disjoint Kc Γ := by
    rw [disjoint_left]
    rintro y ⟨hys, hyw⟩ hyΓ
    have hyr : ‖y - x₀‖ = r := mem_sphere_iff_norm.1 hys
    have hc := hcone y hyΓ (by rw [hyr]; exact hrr₁)
    rw [hyr, real_inner_comm] at hc
    have h1 : inner ℝ w (y - x₀) ≤ ε * r := (le_abs_self _).trans hc
    simp only [mem_ofPred_eq] at hyw
    nlinarith
  obtain ⟨t₂, ht₂, hdisj⟩ := eventually_disjoint_inside h hKc hKcΓ
  -- leaf points close to `x₀`
  set δ := min (r / 2) (M * r ^ 2 / (8 * (‖w‖ + 1))) with hδ_def
  have hδ : 0 < δ := lt_min (half_pos hr) (by positivity)
  have hδ1 : δ ≤ r / 2 := min_le_left _ _
  have hδ2 : δ ≤ M * r ^ 2 / (8 * (‖w‖ + 1)) := min_le_right _ _
  obtain ⟨t₃, ht₃, hnear⟩ := exists_leaf_near h hx₀ hδ
  have ht₄ : min t₂ t₃ ∈ I := by
    rcases min_choice t₂ t₃ with hm | hm <;> rw [hm]
    · exact ht₂
    · exact ht₃
  obtain ⟨t, ht, htt₄, htanS⟩ := htan _ ht₄
  obtain ⟨z, hzS, hzx⟩ := hnear t ht (htt₄.le.trans (min_le_right _ _))
  have hdisjt := hdisj t ht (htt₄.le.trans (min_le_left _ _))
  -- the test function and its maximum on the leaf inside the closed ball
  set φ : E3 → ℝ := fun y => inner ℝ w (y - x₀) - M * ‖y - x₀‖ ^ 2 with hφ_def
  have hφcd : ContDiff ℝ 1 φ :=
    (contDiff_const.inner ℝ (contDiff_id.sub contDiff_const)).sub
      (contDiff_const.mul ((contDiff_id.sub contDiff_const).norm_sq ℝ))
  set Q := leaf (U \ Γ) s t ∩ Metric.closedBall x₀ r with hQ_def
  have hQ : IsCompact Q := (h.label.compact t ht).inter_right Metric.isClosed_closedBall
  have hzd : ‖z - x₀‖ < δ := by rwa [← dist_eq_norm]
  have hzQ : z ∈ Q := ⟨hzS, by rw [Metric.mem_closedBall, dist_eq_norm]; linarith⟩
  obtain ⟨y, hyQ, hmax⟩ := hQ.exists_isMaxOn ⟨z, hzQ⟩ hφcd.continuous.continuousOn
  have hφz : -(M * r ^ 2 / 2) < φ z := by
    have h1 : -(‖w‖ * ‖z - x₀‖) ≤ inner ℝ w (z - x₀) := by
      have := abs_real_inner_le_norm w (z - x₀)
      linarith [neg_abs_le (inner ℝ w (z - x₀))]
    have h2 : (‖w‖ + 1) * δ ≤ M * r ^ 2 / 8 := by
      have hpos : 0 < 8 * (‖w‖ + 1) := by positivity
      have := (le_div_iff₀ hpos).1 hδ2
      linarith
    have h3 : ‖w‖ * ‖z - x₀‖ ≤ (‖w‖ + 1) * δ := by
      have : ‖w‖ * ‖z - x₀‖ ≤ (‖w‖ + 1) * ‖z - x₀‖ := by nlinarith [norm_nonneg (z - x₀)]
      exact this.trans (mul_le_mul_of_nonneg_left hzd.le (by positivity))
    have h4 : M * ‖z - x₀‖ ^ 2 ≤ M * r ^ 2 / 4 := by
      have hz2 : ‖z - x₀‖ ^ 2 ≤ (r / 2) ^ 2 :=
        pow_le_pow_left₀ (norm_nonneg _) (hzd.le.trans hδ1) 2
      nlinarith
    have hMr2 : 0 < M * r ^ 2 := by positivity
    simp only [hφ_def]
    linarith
  have hyφ : φ z ≤ φ y := hmax hzQ
  have hyb : ‖y - x₀‖ ≤ r := by
    have := hyQ.2; rwa [Metric.mem_closedBall, dist_eq_norm] at this
  -- the maximum is attained inside the ball
  have hy_int : ‖y - x₀‖ < r := by
    refine lt_of_le_of_ne hyb fun hyr => ?_
    have hyK : y ∉ Kc := fun hyK => disjoint_left.1 hdisjt hyK (leaf_subset_inside hyQ.1)
    have hyw : inner ℝ w (y - x₀) < M * r ^ 2 / 2 := by
      by_contra hcon
      exact hyK ⟨mem_sphere_iff_norm.2 hyr, not_lt.1 hcon⟩
    have : φ y < -(M * r ^ 2 / 2) := by
      simp only [hφ_def]; rw [hyr]; linarith
    linarith
  have hyV : y ∈ U \ Γ := hyQ.1.1
  have hys : s y = t := hyQ.1.2
  obtain ⟨-, hZw, hZn⟩ := hρ₀b (show dist y x₀ < ρ₀ by rw [dist_eq_norm]; linarith)
  -- local maximum on the level set
  have hloc : IsLocalMaxOn φ {x | s x = s y} y := by
    have hnhd : (U \ Γ) ∩ Metric.ball x₀ r ∈ 𝓝 y :=
      (h.label.isOpen.inter Metric.isOpen_ball).mem_nhds
        ⟨hyV, by rw [Metric.mem_ball, dist_eq_norm]; exact hy_int⟩
    apply Filter.mem_of_superset (inter_mem_nhdsWithin _ hnhd)
    rintro x ⟨hxs, hxV, hxb⟩
    exact hmax ⟨⟨hxV, hxs.trans hys⟩, Metric.ball_subset_closedBall hxb⟩
  -- Lagrange multipliers
  have hs_strict : HasStrictFDerivAt s (fderiv ℝ s y) y :=
    (h.label.smooth.contDiffAt (h.label.isOpen.mem_nhds hyV)).hasStrictFDerivAt_fderiv (by simp)
  have hφd := ((innerSL ℝ w).hasFDerivAt.comp y ((hasFDerivAt_id y).sub_const x₀)).sub
    (((hasFDerivAt_id y).sub_const x₀).norm_sq.const_mul M)
  have hφs := hφcd.contDiffAt.hasStrictFDerivAt hφd one_ne_zero
  obtain ⟨a', b', hab, hcomb⟩ :=
    IsLocalExtrOn.exists_multipliers_of_hasStrictFDerivAt_1d (Or.inr hloc) hs_strict hφs
  have happ := congrArg (fun L : E3 →L[ℝ] ℝ => L (Z y)) hcomb
  simp only [add_apply, smul_apply, sub_apply, ContinuousLinearMap.coe_comp,
    Function.comp_apply, zero_apply, smul_eq_mul, innerSL_apply_apply, id_eq] at happ
  rw [htanS y hyQ.1, mul_zero, zero_add] at happ
  -- the derivative of `φ` along `Z` is positive at `y`
  have hpos : 0 < inner ℝ w (Z y) - M * (2 * inner ℝ (y - x₀) (Z y)) := by
    have h1 : inner ℝ (y - x₀) (Z y) ≤ ‖y - x₀‖ * ‖Z y‖ := real_inner_le_norm _ _
    have h2 : ‖y - x₀‖ * ‖Z y‖ ≤ r * Zmax :=
      mul_le_mul hyb hZn.le (norm_nonneg _) hr.le
    rw [real_inner_comm] at hZw
    have h3 : M * (2 * inner ℝ (y - x₀) (Z y)) ≤ c₀ / 4 := by
      rw [← hMZ]
      calc M * (2 * inner ℝ (y - x₀) (Z y)) = (2 * M) * inner ℝ (y - x₀) (Z y) := by ring
        _ ≤ (2 * M) * (r * Zmax) :=
            mul_le_mul_of_nonneg_left (h1.trans h2) (by positivity)
        _ = 2 * M * r * Zmax := by ring
    linarith
  simp only [ContinuousLinearMap.id_apply, nsmul_eq_mul, Nat.cast_ofNat] at happ
  have hb0 : b' = 0 := by
    rcases mul_eq_zero.1 happ with hb | hb
    · exact hb
    · exfalso; linarith
  rw [hb0, zero_smul, add_zero] at hcomb
  have ha0 : a' ≠ 0 := fun ha => hab (Prod.mk_eq_zero.2 ⟨ha, hb0⟩)
  have hds : fderiv ℝ s y = 0 := (smul_eq_zero.1 hcomb).resolve_left ha0
  apply h.label.regular y hyV
  simp [gradient, hds]

end Axial

end QS
