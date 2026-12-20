module

public import QS.Defs.ActionAverage
public import QS.Defs.AngularAction
public import QS.Defs.RotationJets
public import QS.Proofs.ZeroJoinSlab
import QS.Proofs.ZeroJoinReference
import QS.Proofs.ZeroJoinFrame
import QS.Proofs.PropagateFlat
import QS.Proofs.PropagateFlow
import QS.Lib.FrenetCross
import QS.Lib.Vector3
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Analysis.InnerProductSpace.Calculus

/-! Lane M310, B4.5 §1 ("Objects"): the rotation mean `ψ̄ = actionMean (rotatePoint o e) Ψ` of
the primitive on a rotation-invariant collar `W` of the join `S`.

The proofs are M250's (`ZeroJoinAverage`, `ZeroJoinReference`, `ZeroJoinFacts`), with the
hypotheses of `ZeroJoinSetting` replaced by the ones they use: the primitive `∇Ψ = B × K`, a
smooth generator `K`, and `K - R` flat on `S`. The pairing need not vanish at the join, and the
collar is any open rotation-invariant `W` with `S ⊆ W ⊆ V` instead of a thickening.

`ψ̄` is smooth on `W`, rotation invariant, `ψ̄ = 0` on `S` when `Ψ = 0` there, and `dψ̄ = dΨ` on
`S` (`mean_props`); `∇ψ̄` is rotation equivariant on `W` (`gradient_mean_equivariant`). -/

public section

namespace QS.FlatFrontierMean

open Set Real Metric
open scoped ContDiff

variable {V : Set E3} {B K : E3 → E3} {Ψ : E3 → ℝ} {o e : E3}

theorem actionMean_eq_orbitMean : actionMean (rotatePoint o e) Ψ = orbitMean o e Ψ := by
  funext x
  simp only [actionMean, orbitMean]
  rw [div_eq_inv_mul]

/-- Along the rotation orbit, `d/du Ψ(T_u x) = -⟨∇Ψ, K - R⟩(T_u x)`, as `∇Ψ = B × K ⊥ K`. -/
theorem hasDerivAt_rotate (hV : IsOpen V) (he : ‖e‖ = 1) (hP : IsActionPrimitive V B K Ψ)
    {x : E3} {u : ℝ} (hu : rotatePoint o e u x ∈ V) :
    HasDerivAt (fun t => Ψ (rotatePoint o e t x))
      (-inner ℝ (gradient Ψ (rotatePoint o e u x))
        ((K - rotationField o e) (rotatePoint o e u x))) u := by
  set y := rotatePoint o e u x
  have hΨd : DifferentiableAt ℝ Ψ y :=
    (hP.smooth.contDiffAt (hV.mem_nhds hu)).differentiableAt (by simp)
  have hc := hΨd.hasFDerivAt.comp_hasDerivAt u (hasDerivAt_rotatePoint he x u)
  refine hc.congr_deriv ?_
  have hK : inner ℝ (gradient Ψ y) (K y) = 0 := by
    rw [hP.gradient_eq y hu]; exact inner_cross_self_right _ _
  rw [fderiv_eq_inner_gradient, Pi.sub_apply, inner_sub_right, hK]
  ring

/-- `Ψ - ψ̄` has small variation when `⟨∇Ψ, K - R⟩` varies by at most `L |x - y|` between
corresponding points of the two orbits (M250 `abs_sub_orbitMean_sub_le`). -/
theorem abs_sub_orbitMean_sub_le (hV : IsOpen V) (he : ‖e‖ = 1)
    (hP : IsActionPrimitive V B K Ψ) {x y : E3}
    (hx : ∀ u, rotatePoint o e u x ∈ V) (hy : ∀ u, rotatePoint o e u y ∈ V) {L : ℝ}
    (hL : ∀ t, |inner ℝ (gradient Ψ (rotatePoint o e t x))
        ((K - rotationField o e) (rotatePoint o e t x)) -
      inner ℝ (gradient Ψ (rotatePoint o e t y))
        ((K - rotationField o e) (rotatePoint o e t y))| ≤ L * ‖x - y‖) :
    |(Ψ x - orbitMean o e Ψ x) - (Ψ y - orbitMean o e Ψ y)| ≤ 2 * π * (L * ‖x - y‖) := by
  set D := fun z u => Ψ (rotatePoint o e u z) - Ψ z with hD
  have hdx := fun u => hasDerivAt_rotate hV he hP (hx u)
  have hdy := fun u => hasDerivAt_rotate hV he hP (hy u)
  have hLy : 0 ≤ L * ‖x - y‖ := (abs_nonneg _).trans (hL 0)
  have hseg : ∀ u ∈ Icc 0 (2 * π), ‖D x u - D y u‖ ≤ L * ‖x - y‖ * (2 * π) := by
    intro u hu
    have hmv := norm_image_sub_le_of_norm_deriv_le_segment' (a := 0) (b := 2 * π)
      (f := fun t => Ψ (rotatePoint o e t x) - Ψ (rotatePoint o e t y)) (C := L * ‖x - y‖)
      (fun t _ => ((hdx t).sub (hdy t)).hasDerivWithinAt)
      (fun t _ => by rw [Real.norm_eq_abs, neg_sub_neg, abs_sub_comm]; exact hL t) u hu
    simp only [rotatePoint_zero] at hmv
    have e1 : D x u - D y u =
        Ψ (rotatePoint o e u x) - Ψ (rotatePoint o e u y) - (Ψ x - Ψ y) := by
      simp only [hD]; ring
    rw [e1]
    exact hmv.trans (mul_le_mul_of_nonneg_left (by linarith [hu.1, hu.2]) hLy)
  have hcx : Continuous fun t => Ψ (rotatePoint o e t x) :=
    continuous_iff_continuousAt.2 fun t => (hdx t).continuousAt
  have hcy : Continuous fun t => Ψ (rotatePoint o e t y) :=
    continuous_iff_continuousAt.2 fun t => (hdy t).continuousAt
  have hmean : ∀ z, Continuous (fun t => Ψ (rotatePoint o e t z)) →
      Ψ z - orbitMean o e Ψ z = -((2 * π)⁻¹ * ∫ u in (0 : ℝ)..2 * π, D z u) := by
    intro z hc
    simp only [hD]
    rw [intervalIntegral.integral_sub (hc.intervalIntegrable _ _) intervalIntegrable_const,
      intervalIntegral.integral_const, orbitMean, smul_eq_mul, sub_zero, mul_sub,
      ← mul_assoc (2 * π)⁻¹ (2 * π), inv_mul_cancel₀ two_pi_pos.ne', one_mul]
    ring
  have hix : IntervalIntegrable (fun u => D x u) MeasureTheory.volume 0 (2 * π) :=
    (hcx.sub continuous_const).intervalIntegrable _ _
  have hiy : IntervalIntegrable (fun u => D y u) MeasureTheory.volume 0 (2 * π) :=
    (hcy.sub continuous_const).intervalIntegrable _ _
  rw [hmean x hcx, hmean y hcy, ← neg_sub', abs_neg, ← mul_sub,
    ← intervalIntegral.integral_sub hix hiy, abs_mul, abs_of_pos (inv_pos.2 two_pi_pos)]
  have hint := intervalIntegral.norm_integral_le_of_norm_le_const (a := 0) (b := 2 * π)
    (C := L * ‖x - y‖ * (2 * π)) (f := fun u => D x u - D y u) fun u hu => by
      rw [uIoc_of_le two_pi_pos.le] at hu
      exact hseg u (Ioc_subset_Icc_self hu)
  rw [sub_zero, abs_of_pos two_pi_pos, Real.norm_eq_abs] at hint
  calc (2 * π)⁻¹ * |∫ u in (0 : ℝ)..2 * π, (D x u - D y u)|
      ≤ (2 * π)⁻¹ * (L * ‖x - y‖ * (2 * π) * (2 * π)) :=
        mul_le_mul_of_nonneg_left hint (inv_nonneg.2 two_pi_pos.le)
    _ = 2 * π * (L * ‖x - y‖) := by field_simp

/-- Order one of flatness: `D(K - R) = 0` on `S`. -/
theorem fderiv_departure_eq_zero {S : Set E3} (hflat : MatchesRotationToAllOrders S K o e) :
    ∀ x ∈ S, fderiv ℝ (K - rotationField o e) x = 0 := by
  intro x hx
  ext w : 1
  have h1 := congrArg (fun L => L (fun _ => w)) (hflat x hx 1)
  simpa only [iteratedFDeriv_one_apply, zero_apply] using h1

/-- `⟨∇Ψ, K - R⟩` has zero derivative on `S`. -/
theorem fderiv_primitive_departure_eq_zero (hV : IsOpen V) (hP : IsActionPrimitive V B K Ψ)
    (hK : ContDiffOn ℝ ∞ K V) {S : Set E3} (hSV : S ⊆ V)
    (hflat : MatchesRotationToAllOrders S K o e) :
    ∀ x ∈ S, fderiv ℝ (fun y => inner ℝ (gradient Ψ y) ((K - rotationField o e) y)) x = 0 := by
  intro x hx
  have hgr : DifferentiableAt ℝ (gradient Ψ) x :=
    ((contDiffOn_gradient hP.smooth hV).contDiffAt (hV.mem_nhds (hSV hx))).differentiableAt
      (by simp)
  have hvd : DifferentiableAt ℝ (K - rotationField o e) x :=
    ((hK.sub (contDiff_rotationField o e).contDiffOn).contDiffAt
      (hV.mem_nhds (hSV hx))).differentiableAt (by simp)
  rw [(hgr.hasFDerivAt.inner ℝ hvd.hasFDerivAt).fderiv]
  ext w
  simp only [ContinuousLinearMap.comp_apply, ContinuousLinearMap.prod_apply, fderivInnerCLM_apply,
    fderiv_departure_eq_zero hflat x hx, Pi.sub_apply, eqOn_of_matchesRotationToAllOrders hflat hx,
    sub_self, zero_apply, inner_zero_right, add_zero]

/-- **`dψ̄ = dΨ` on the join** (M250 `fderiv_orbitMean_eq_on_leaf`, on a collar `W`). -/
theorem fderiv_orbitMean_eq (hV : IsOpen V) (he : ‖e‖ = 1) (hP : IsActionPrimitive V B K Ψ)
    (hK : ContDiffOn ℝ ∞ K V) {S : Set E3} (hS : IsCompact S)
    (hSinv : ∀ y ∈ S, ∀ φ : ℝ, rotatePoint o e φ y ∈ S)
    (hflat : MatchesRotationToAllOrders S K o e) {W : Set E3} (hW : IsOpen W) (hWV : W ⊆ V)
    (hWinv : ∀ y ∈ W, ∀ u : ℝ, rotatePoint o e u y ∈ W) (hSW : S ⊆ W) :
    ∀ x ∈ S, fderiv ℝ (orbitMean o e Ψ) x = fderiv ℝ Ψ x := by
  intro x hx
  set g := fun y => inner ℝ (gradient Ψ y) ((K - rotationField o e) y) with hgdef
  have hSV : S ⊆ V := hSW.trans hWV
  have hg : ContDiffOn ℝ ∞ g V :=
    (contDiffOn_gradient hP.smooth hV).inner ℝ (hK.sub (contDiff_rotationField o e).contDiffOn)
  have hψ : ContDiffOn ℝ ∞ (orbitMean o e Ψ) W :=
    contDiffOn_orbitMean hP.smooth hW fun y hy u => hWV (hWinv y hy u)
  have hΨd : DifferentiableAt ℝ Ψ x :=
    (hP.smooth.contDiffAt (hV.mem_nhds (hSV hx))).differentiableAt (by simp)
  have hψd : DifferentiableAt ℝ (orbitMean o e Ψ) x :=
    (hψ.contDiffAt (hW.mem_nhds (hSW hx))).differentiableAt (by simp)
  obtain ⟨r, hr0, hrW⟩ := Metric.isOpen_iff.1 hW x (hSW hx)
  have hbound : ∀ η > 0, ‖fderiv ℝ Ψ x - fderiv ℝ (orbitMean o e Ψ) x‖ ≤ 2 * π * η := by
    intro η hη
    have hc1 : ContinuousOn (fun y => ‖fderiv ℝ g y‖) V :=
      (hg.continuousOn_fderiv_of_isOpen hV (by simp)).norm
    set U := V ∩ (fun y => ‖fderiv ℝ g y‖) ⁻¹' Set.Iio η with hUdef
    have hUo : IsOpen U := hc1.isOpen_inter_preimage hV isOpen_Iio
    have hSU : S ⊆ U := fun y hy => ⟨hSV hy, by
      simp only [Set.mem_preimage, Set.mem_Iio, hgdef]
      rw [fderiv_primitive_departure_eq_zero hV hP hK hSV hflat y hy, norm_zero]; exact hη⟩
    obtain ⟨δ, hδ, hδU⟩ := hS.exists_cthickening_subset_open hUo hSU
    rw [← fderiv_sub hΨd hψd]
    refine norm_fderiv_le_of_lip' ℝ (by positivity) ?_
    filter_upwards [ball_mem_nhds x (lt_min hδ hr0)] with y hy
    have hyx : dist y x < min δ r := hy
    have hyW : y ∈ W := hrW (lt_of_lt_of_le hyx (min_le_right _ _))
    have hL : ∀ t, |g (rotatePoint o e t y) - g (rotatePoint o e t x)| ≤ η * ‖y - x‖ := by
      intro t
      set z := rotatePoint o e t x
      have hzS : z ∈ S := hSinv x hx t
      have hball : Metric.ball z δ ⊆ U := fun w hw =>
        hδU (thickening_subset_cthickening δ S (mem_thickening_iff.2 ⟨z, hzS, hw⟩))
      have hyz : rotatePoint o e t y ∈ Metric.ball z δ := by
        rw [Metric.mem_ball, dist_rotatePoint he]
        exact lt_of_lt_of_le hyx (min_le_left _ _)
      have hmv := Convex.norm_image_sub_le_of_norm_fderiv_le (f := g) (C := η)
        (fun w hw => (hg.contDiffAt (hV.mem_nhds (hball hw).1)).differentiableAt (by simp))
        (fun w hw => (hball hw).2.le) (convex_ball z δ) (Metric.mem_ball_self hδ) hyz
      rw [Real.norm_eq_abs, ← dist_eq_norm, dist_rotatePoint he, dist_eq_norm] at hmv
      exact hmv
    have H := abs_sub_orbitMean_sub_le hV he hP (x := y) (y := x)
      (fun u => hWV (hWinv y hyW u)) (fun u => hWV (hWinv x (hSW hx) u)) (L := η) hL
    rw [Real.norm_eq_abs]
    calc |(Ψ y - orbitMean o e Ψ y) - (Ψ x - orbitMean o e Ψ x)| ≤ 2 * π * (η * ‖y - x‖) := H
      _ = 2 * π * η * ‖y - x‖ := by ring
  have hzero : ‖fderiv ℝ Ψ x - fderiv ℝ (orbitMean o e Ψ) x‖ = 0 := by
    refine le_antisymm ?_ (norm_nonneg _)
    by_contra hpos
    push Not at hpos
    have := hbound (‖fderiv ℝ Ψ x - fderiv ℝ (orbitMean o e Ψ) x‖ / (4 * π)) (by positivity)
    have hπ : 0 < π := pi_pos
    have : 2 * π * (‖fderiv ℝ Ψ x - fderiv ℝ (orbitMean o e Ψ) x‖ / (4 * π)) =
        ‖fderiv ℝ Ψ x - fderiv ℝ (orbitMean o e Ψ) x‖ / 2 := by field_simp; ring
    linarith
  rw [norm_eq_zero, sub_eq_zero] at hzero
  exact hzero.symm

/-- **The rotation mean on the collar** (M280 proofs/B4.5 §1, "Objects": `ψ = orbitMean o e Ψ`
on `U₀`, `ψ - Ψ` flat on `S₀`; here to first order). -/
theorem mean_props (hV : IsOpen V) (he : ‖e‖ = 1) (hP : IsActionPrimitive V B K Ψ)
    (hK : ContDiffOn ℝ ∞ K V) {S : Set E3} (hS : IsCompact S)
    (hSinv : ∀ y ∈ S, ∀ φ : ℝ, rotatePoint o e φ y ∈ S)
    (hflat : MatchesRotationToAllOrders S K o e) (hzero : ∀ x ∈ S, Ψ x = 0) {W : Set E3}
    (hW : IsOpen W) (hWV : W ⊆ V) (hWinv : ∀ y ∈ W, ∀ u : ℝ, rotatePoint o e u y ∈ W)
    (hSW : S ⊆ W) :
    ContDiffOn ℝ ∞ (actionMean (rotatePoint o e) Ψ) W ∧
      (∀ y : E3, ∀ φ : ℝ, actionMean (rotatePoint o e) Ψ (rotatePoint o e φ y) =
        actionMean (rotatePoint o e) Ψ y) ∧
      (∀ x ∈ S, actionMean (rotatePoint o e) Ψ x = 0) ∧
      ∀ x ∈ S, fderiv ℝ (actionMean (rotatePoint o e) Ψ) x = fderiv ℝ Ψ x := by
  rw [actionMean_eq_orbitMean]
  exact ⟨contDiffOn_orbitMean hP.smooth hW fun y hy u => hWV (hWinv y hy u),
    fun y φ => orbitMean_rotatePoint he o Ψ y φ,
    fun x hx => orbitMean_eq_of_const hSinv hzero hx,
    fderiv_orbitMean_eq hV he hP hK hS hSinv hflat hW hWV hWinv hSW⟩

/-- **`∇ψ̄` is rotation equivariant** on the collar (M250 `gradient_orbitMean_equivariant`), so
`X = ∇ψ̄/|∇ψ̄|²` commutes with the rotations there. -/
theorem gradient_mean_equivariant (he : ‖e‖ = 1) {W : Set E3} (hW : IsOpen W)
    (hWinv : ∀ y ∈ W, ∀ u : ℝ, rotatePoint o e u y ∈ W)
    (hψ : ContDiffOn ℝ ∞ (actionMean (rotatePoint o e) Ψ) W) :
    ∀ y ∈ W, ∀ φ : ℝ, gradient (actionMean (rotatePoint o e) Ψ) (rotatePoint o e φ y) =
      rotateVector e φ (gradient (actionMean (rotatePoint o e) Ψ) y) := by
  intro y hy φ
  have hd : DifferentiableAt ℝ (actionMean (rotatePoint o e) Ψ) (rotatePoint o e φ y) :=
    (hψ.contDiffAt (hW.mem_nhds (hWinv y hy φ))).differentiableAt (by simp)
  refine gradient_equivariant he (fun z => ?_) hd
  rw [actionMean_eq_orbitMean]
  exact orbitMean_rotatePoint he o Ψ z φ

end QS.FlatFrontierMean

end
