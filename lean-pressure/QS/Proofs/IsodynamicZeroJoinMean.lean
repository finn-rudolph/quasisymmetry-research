module

public import QS.Proofs.IsodynamicZeroJoinModes
import QS.Lib.FrenetCross
import QS.Proofs.ZeroJoinCompare
import QS.Proofs.ZeroJoinMean
import QS.Proofs.ZeroJoinLeaves
import QS.Proofs.ZeroJoinTorus
import Mathlib.Analysis.Calculus.ContDiff.RCLike
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.ODE.Gronwall
import Mathlib.Topology.Algebra.MetricSpace.Lipschitz
import Mathlib.Topology.MetricSpace.Thickening
import Mathlib.Topology.Order.LeftRightNhds

/-! Lane M318, B4.4b. The zero mode of companion 34 (X155/continuation §1) on an isodynamic
join. The proofs are those of `zeroJoin_orbit_comparison` (`ZeroJoinCompare`) and
`zeroJoin_mean_mode` (`ZeroJoinMean`), with `ZeroJoinSetting` replaced by `IsoJoin.Core`.
The only change: the slabs shrink to the leaf by their reach (`IsoZeroJoin.eventually_subset`)
instead of `ZeroJoinSetting.joinSlab_subset`, and the Lipschitz collar is the slab collar. -/

public section

namespace QS.IsoZeroJoin

open Set Metric Real Filter Topology MeasureTheory
open scoped ContDiff NNReal

variable {d : IsoJoin} {c r σ : ℝ}

/-- The departure is smooth on the band. -/
theorem contDiffOn_departure (core : d.Core) :
    ContDiffOn ℝ ∞ (d.K - rotationField d.o d.e) d.V :=
  core.action.action.generator_smooth.sub (contDiff_rotationField d.o d.e).contDiffOn

/-- The departure and its derivative are small on a neighbourhood of the joining leaf. -/
theorem departure_small_near_leaf (core : d.Core) {η : ℝ} (hη : 0 < η) :
    ∃ U : Set E3, IsOpen U ∧ d.S ⊆ U ∧ U ⊆ d.V ∧
      ∀ y ∈ U, ‖(d.K - rotationField d.o d.e) y‖ < η ∧
        ‖fderiv ℝ (d.K - rotationField d.o d.e) y‖ < η := by
  have hV : IsOpen d.V := core.band.label.isOpen
  have hv := contDiffOn_departure core
  have hc0 : ContinuousOn (fun y => ‖(d.K - rotationField d.o d.e) y‖) d.V :=
    hv.continuousOn.norm
  have hc1 : ContinuousOn (fun y => ‖fderiv ℝ (d.K - rotationField d.o d.e) y‖) d.V :=
    (hv.continuousOn_fderiv_of_isOpen hV (by simp)).norm
  have hU0 := hc0.isOpen_inter_preimage hV isOpen_Iio (t := Iio η)
  have hU1 := hc1.isOpen_inter_preimage hV isOpen_Iio (t := Iio η)
  have hS0 : ∀ x ∈ d.S, ‖(d.K - rotationField d.o d.e) x‖ < η := fun x hx => by
    rw [Pi.sub_apply, eqOn_of_matchesRotationToAllOrders core.flat hx, sub_self, norm_zero]
    exact hη
  have hS1 : ∀ x ∈ d.S, ‖fderiv ℝ (d.K - rotationField d.o d.e) x‖ < η := fun x hx => by
    have h0 : fderiv ℝ (d.K - rotationField d.o d.e) x = 0 := by
      ext w : 1
      have h1 := congrArg (fun L => L (fun _ => w)) (core.flat x hx 1)
      simpa only [iteratedFDeriv_one_apply, zero_apply] using h1
    rw [h0, norm_zero]
    exact hη
  refine ⟨_, hU0.inter hU1, fun x hx => ⟨⟨hx.1, hS0 x hx⟩, ⟨hx.1, hS1 x hx⟩⟩,
    fun x hx => hx.1.1, fun y hy => ⟨hy.1.2, hy.2.2⟩⟩

/-- **Orbit comparison** (34's `zeroJoin_orbit_comparison`), for one collar radius and side,
given the reach of the slabs. -/
theorem orbit_comparison (core : d.Core) (hr : 0 < r) (hrV : cthickening r d.S ⊆ d.V)
    {C : Set E3}
    (reach : ∃ M > 0, ∀ᶠ ε in 𝓝[>] (0 : ℝ), ∀ x ∈ joinSlab d.S d.o d.e d.Ψ c r σ ε,
      ∃ z ∈ d.S, ‖x - z‖ ≤ M * ε ∧ segment ℝ z x ⊆ C) :
    ∀ η > 0, ∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, ∀ M : ℝ,
      (∀ y ∈ joinSlab d.S d.o d.e d.Ψ c r σ ε, ∀ i,
        |(d.K - rotationField d.o d.e) y i| ≤ M) →
      ∀ x ∈ joinSlab d.S d.o d.e d.Ψ c r σ ε, ∀ u ∈ Icc 0 (2 * π),
        ‖(d.K - rotationField d.o d.e) (rotatePoint d.o d.e u x) -
          (d.K - rotationField d.o d.e) (d.Φ u x)‖ ≤ η * M := by
  intro η hη
  set S := d.S with hSdef
  set v := d.K - rotationField d.o d.e with hvdef
  have hV : IsOpen d.V := core.band.label.isOpen
  have hScpt : IsCompact S := compact core
  have hSinv := leaf_rotates core
  -- `K` is Lipschitz on the compact collar
  have hCc : IsCompact (cthickening r S) := hScpt.cthickening
  obtain ⟨L, hL⟩ : ∃ L, LipschitzOnWith L d.K (cthickening r S) := by
    refine LocallyLipschitzOn.exists_lipschitzOnWith_of_compact hCc fun x hx => ?_
    have hK1 : ContDiffAt ℝ 1 d.K x :=
      (core.action.action.generator_smooth.contDiffAt (hV.mem_nhds (hrV hx))).of_le (by simp)
    obtain ⟨L', t, ht, hlip⟩ := hK1.exists_lipschitzOnWith
    exact ⟨L', t, mem_nhdsWithin_of_mem_nhds ht, hlip⟩
  -- constants
  set G := gronwallBound 0 (L : ℝ) 1 (2 * π) with hGdef
  have hG0 : 0 ≤ G := by
    have := gronwallBound_one_mono (L := (L : ℝ)) L.2 two_pi_pos.le
    rwa [gronwallBound_x0] at this
  set η₁ := η / (3 * G + 1) with hη₁def
  have hη₁ : 0 < η₁ := by positivity
  obtain ⟨U₁, hU₁o, hSU₁, hU₁V, hU₁⟩ := departure_small_near_leaf core hη₁
  obtain ⟨ρ₂, hρ₂, hρ₂U⟩ := hScpt.exists_cthickening_subset_open hU₁o hSU₁
  set ρ := ρ₂ / 2 with hρdef
  have hρ : 0 < ρ := by positivity
  set β := ρ / (3 * G + 1) with hβdef
  have hβ : 0 < β := by positivity
  obtain ⟨U₂, hU₂o, hSU₂, hU₂V, hU₂⟩ := departure_small_near_leaf core hβ
  obtain ⟨δl, hδl, hleaf⟩ := leaves_subset_of_open core.band core.mem
    (isOpen_thickening (δ := r)) (self_subset_thickening hr S)
  have hscont : ContinuousOn d.s d.V := core.band.label.smooth.continuousOn
  set U := thickening ρ S ∩ U₂ ∩ (d.V ∩ d.s ⁻¹' ball d.t₀ δl) with hUdef
  have hUo : IsOpen U :=
    (isOpen_thickening.inter hU₂o).inter (hscont.isOpen_inter_preimage hV isOpen_ball)
  have hSU : S ⊆ U := fun x hx => ⟨⟨self_subset_thickening hρ S hx, hSU₂ hx⟩, hx.1, by
    simp only [mem_preimage, hx.2, mem_ball, dist_self, hδl]⟩
  obtain ⟨ε₁, hε₁, hsub⟩ :=
    mem_nhdsGT_iff_exists_Ioc_subset.mp (eventually_subset reach hScpt hUo hSU)
  refine ⟨ε₁, hε₁, fun ε hε M hM x hx u hu => ?_⟩
  have hD : ∀ t, rotatePoint d.o d.e t x ∈ joinSlab S d.o d.e d.Ψ c r σ ε := fun t =>
    rotatePoint_mem_joinSlab core.unit hSinv hx t
  have hDU : ∀ t, rotatePoint d.o d.e t x ∈ U := fun t => hsub hε (hD t)
  have hM0 : 0 ≤ M := (abs_nonneg _).trans (hM x hx 0)
  set M₃ := min (3 * M) β with hM₃def
  have hM₃0 : 0 ≤ M₃ := le_min (by linarith) hβ.le
  have hvT : ∀ t, ‖v (rotatePoint d.o d.e t x)‖ ≤ M₃ := fun t =>
    le_min (norm_le_three_mul_of_abs_le (hM _ (hD t))) (hU₂ _ (hDU t).1.2).1.le
  have hxV : x ∈ d.V := (hDU 0 |> fun h' => by rw [rotatePoint_zero] at h'; exact h'.2.1)
  have hxs : |d.s x - d.t₀| < δl := by
    have h' := hDU 0
    rw [rotatePoint_zero] at h'
    have := h'.2.2
    rwa [mem_preimage, mem_ball, Real.dist_eq] at this
  -- the `K`-orbit stays on the leaf through `x`, inside the collar
  have hgC : ∀ t, d.Φ t x ∈ cthickening r S := by
    intro t
    have hmem : d.Φ t x ∈ leaf d.V d.s (d.s x) :=
      ⟨core.action.action.image_eq t ▸ mem_image_of_mem (d.Φ t) hxV,
        core.action.label_invariant x hxV t⟩
    exact thickening_subset_cthickening r S (hleaf (d.s x) hxs hmem)
  have hfC : ∀ t, rotatePoint d.o d.e t x ∈ cthickening r S := fun t => (hD t).1
  -- Grönwall over `[0, 2π]`
  have hgr := dist_le_of_approx_trajectories_ODE_of_mem (v := fun _ => d.K)
    (s := fun _ => cthickening r S) (K := L) (a := 0) (b := 2 * π)
    (f := fun t => rotatePoint d.o d.e t x)
    (f' := fun t => rotationField d.o d.e (rotatePoint d.o d.e t x))
    (g := fun t => d.Φ t x) (g' := fun t => d.K (d.Φ t x)) (εf := M₃) (εg := 0) (δ := 0)
    (fun _ _ => hL)
    (continuous_rotatePoint_angle d.o d.e x).continuousOn
    (fun t _ => (hasDerivAt_rotatePoint core.unit x t).hasDerivWithinAt)
    (fun t _ => by
      rw [dist_eq_norm, ← norm_neg, neg_sub]
      exact hvT t)
    (fun t _ => hfC t)
    (continuous_iff_continuousAt.2 fun t =>
      (core.action.action.velocity x hxV t).continuousAt).continuousOn
    (fun t _ => (core.action.action.velocity x hxV t).hasDerivWithinAt)
    (fun t _ => by simp)
    (fun t _ => hgC t)
    (by simp [rotatePoint_zero, core.action.action.zero x hxV])
    u hu
  rw [add_zero, sub_zero, gronwallBound_zero_eq_mul] at hgr
  have hdist : dist (rotatePoint d.o d.e u x) (d.Φ u x) ≤ M₃ * G :=
    hgr.trans (mul_le_mul_of_nonneg_left (gronwallBound_one_mono L.2 hu.2) hM₃0)
  have hρlt : M₃ * G < ρ := by
    have h1 : M₃ * G ≤ β * G := mul_le_mul_of_nonneg_right (min_le_right _ _) hG0
    have h2 : β * G < ρ := by
      rw [hβdef, div_mul_eq_mul_div, div_lt_iff₀ (by positivity)]
      nlinarith
    linarith
  -- mean value inequality on a ball around `T_u x`
  set y := rotatePoint d.o d.e u x
  obtain ⟨z, hz, hyz⟩ := mem_thickening_iff.1 (hDU u).1.1
  have hball : ball y ρ ⊆ U₁ := fun w hw =>
    hρ₂U (thickening_subset_cthickening ρ₂ S (mem_thickening_iff.2 ⟨z, hz, by
      have := dist_triangle w y z
      rw [mem_ball] at hw
      linarith⟩))
  have hmv := Convex.norm_image_sub_le_of_norm_fderiv_le (f := v) (C := η₁)
    (fun w hw => ((contDiffOn_departure core).contDiffAt
      (hV.mem_nhds (hU₁V (hball hw)))).differentiableAt (by simp))
    (fun w hw => (hU₁ w (hball hw)).2.le) (convex_ball y ρ)
    (show d.Φ u x ∈ ball y ρ by rw [mem_ball, dist_comm]; exact hdist.trans_lt hρlt)
    (mem_ball_self hρ)
  calc ‖v y - v (d.Φ u x)‖ ≤ η₁ * ‖y - d.Φ u x‖ := hmv
    _ ≤ η₁ * (M₃ * G) := by
      rw [← dist_eq_norm]; exact mul_le_mul_of_nonneg_left hdist hη₁.le
    _ ≤ η₁ * (3 * M * G) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right (min_le_left _ _) hG0) hη₁.le
    _ = η * M * (3 * G / (3 * G + 1)) := by rw [hη₁def]; field_simp
    _ ≤ η * M * 1 := mul_le_mul_of_nonneg_left
        ((div_le_one (by positivity)).2 (by linarith)) (by positivity)
    _ = η * M := mul_one _

/-- **Zero mode** (34's `zeroJoin_mean_mode`), for one collar radius and side, given the
reach of the slabs. -/
theorem mean_mode (core : d.Core) (hr : 0 < r) (hrV : cthickening r d.S ⊆ d.V)
    {C : Set E3}
    (reach : ∃ M > 0, ∀ᶠ ε in 𝓝[>] (0 : ℝ), ∀ x ∈ joinSlab d.S d.o d.e d.Ψ c r σ ε,
      ∃ z ∈ d.S, ‖x - z‖ ≤ M * ε ∧ segment ℝ z x ⊆ C) :
    ∀ η > 0, ∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, ∀ M : ℝ,
      (∀ y ∈ joinSlab d.S d.o d.e d.Ψ c r σ ε, ∀ i,
        |(d.K - rotationField d.o d.e) y i| ≤ M) →
      ∀ x ∈ joinSlab d.S d.o d.e d.Ψ c r σ ε, ∀ i,
        ‖azimuthalMode d.o d.e (d.K - rotationField d.o d.e) x i 0‖ ≤ η * M := by
  intro η hη
  set S := d.S
  have hSinv := leaf_rotates core
  obtain ⟨ε₀, hε₀, Hε⟩ := orbit_comparison core hr hrV reach η hη
  refine ⟨ε₀, hε₀, fun ε hε M hM x hx i => ?_⟩
  set v := d.K - rotationField d.o d.e
  have hxV : x ∈ d.V := hrV hx.1
  have hcomp := Hε ε hε M hM x hx
  -- the two rotated-back integrands
  set f : ℝ → E3 := fun u => rotatingPullback d.o d.e v x u with hfdef
  set g : ℝ → E3 := fun u => rotateVector d.e (-u) (v (d.Φ u x)) with hgdef
  have hg0 : ∫ u in (0 : ℝ)..2 * π, g u = 0 :=
    integral_rotateBack_flow_eq_zero core.action.action core.unit hxV
  have hmem : ∀ u, d.Φ u x ∈ d.V := fun u =>
    core.action.action.image_eq u ▸ Set.mem_image_of_mem (d.Φ u) hxV
  have hflow : Continuous fun u => d.Φ u x :=
    continuous_iff_continuousAt.2 fun u => (core.action.action.velocity x hxV u).continuousAt
  have hvV : ContinuousOn v d.V := core.action.action.generator_smooth.continuousOn.sub
    (contDiff_rotationField d.o d.e).continuous.continuousOn
  have hgc : Continuous g := by
    have hv : Continuous fun u => v (d.Φ u x) := hvV.comp_continuous hflow hmem
    have h2 : Continuous fun u => cross d.e (v (d.Φ u x)) := continuous_cross continuous_const hv
    have h3 : Continuous fun u => inner ℝ (v (d.Φ u x)) d.e := hv.inner continuous_const
    simp only [hgdef, rotateVector]
    exact (((continuous_cos.comp continuous_neg).smul hv).add
      ((continuous_sin.comp continuous_neg).smul h2)).add
      (((continuous_const.sub (continuous_cos.comp continuous_neg)).mul h3).smul continuous_const)
  have hTmem : ∀ φ, rotatePoint d.o d.e φ x ∈ d.V := fun φ =>
    hrV (rotatePoint_mem_cthickening core.unit hSinv hx.1 φ)
  have hfc : Continuous f := continuous_rotatingPullback hvV hTmem
  have hfic : Continuous fun u => f u i := (PiLp.continuous_apply 2 _ i).comp hfc
  have hgic : Continuous fun u => g u i := (PiLp.continuous_apply 2 _ i).comp hgc
  have hgi : ∫ u in (0 : ℝ)..2 * π, g u i = 0 := by
    have := (PiLp.proj (p := 2) (𝕜 := ℝ) (fun _ : Fin 3 => ℝ) i).intervalIntegral_comp_comm
      (hgc.intervalIntegrable (μ := volume) 0 (2 * π))
    simp only [PiLp.proj_apply] at this
    rw [this, hg0, PiLp.zero_apply]
  have hdiff : ∀ u ∈ Icc (0 : ℝ) (2 * π), |f u i - g u i| ≤ η * M := by
    intro u hu
    have h1 : f u - g u = rotateVector d.e (-u) (v (rotatePoint d.o d.e u x) - v (d.Φ u x)) := by
      simp only [hfdef, hgdef, rotatingPullback, ← rotateCLM_apply, map_sub]
    calc |f u i - g u i| = ‖(f u - g u) i‖ := by rw [PiLp.sub_apply, Real.norm_eq_abs]
      _ ≤ ‖f u - g u‖ := PiLp.norm_apply_le _ i
      _ = ‖v (rotatePoint d.o d.e u x) - v (d.Φ u x)‖ := by rw [h1, norm_rotateVector core.unit]
      _ ≤ η * M := hcomp u hu
  have hint : |∫ u in (0 : ℝ)..2 * π, (f u i - g u i)| ≤ η * M * |2 * π - 0| := by
    have := intervalIntegral.norm_integral_le_of_norm_le_const (a := 0) (b := 2 * π)
      (f := fun u => f u i - g u i) (C := η * M) fun u hu => by
        rw [Real.norm_eq_abs]
        rw [Set.uIoc_of_le two_pi_pos.le] at hu
        exact hdiff u (Set.Ioc_subset_Icc_self hu)
    simpa only [Real.norm_eq_abs] using this
  have hsplit : ∫ u in (0 : ℝ)..2 * π, f u i = ∫ u in (0 : ℝ)..2 * π, (f u i - g u i) := by
    rw [intervalIntegral.integral_sub (hfic.intervalIntegrable _ _)
      (hgic.intervalIntegrable _ _), hgi, sub_zero]
  have hmode : azimuthalMode d.o d.e v x i 0 =
      (1 / (2 * π - 0) : ℝ) • (((∫ u in (0 : ℝ)..2 * π, f u i) : ℝ) : ℂ) := by
    rw [azimuthalMode, fourierCoeffOn_eq_integral]
    simp only [neg_zero, fourier_zero, one_smul, hfdef]
    rw [intervalIntegral.integral_ofReal]
  have hpos : (0 : ℝ) < 2 * π := two_pi_pos
  rw [hmode, norm_smul, Complex.norm_real, Real.norm_eq_abs, Real.norm_eq_abs, hsplit,
    sub_zero, abs_of_pos (by positivity : (0 : ℝ) < 1 / (2 * π))]
  rw [sub_zero, abs_of_pos hpos] at hint
  calc 1 / (2 * π) * |∫ u in (0 : ℝ)..2 * π, (f u i - g u i)|
      ≤ 1 / (2 * π) * (η * M * (2 * π)) := mul_le_mul_of_nonneg_left hint (by positivity)
    _ = η * M := by field_simp

end QS.IsoZeroJoin
