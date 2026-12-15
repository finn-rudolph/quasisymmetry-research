module

public import QS.Proofs.ZeroJoinEstimates
import QS.Proofs.PropagateFlat
import QS.Proofs.ZeroJoinTorus
import QS.Proofs.ZeroJoinSlab
import QS.Proofs.ZeroJoinAverage
import QS.Proofs.ZeroJoinFacts
import QS.Lib.Vector3
import Mathlib.Analysis.Calculus.ParametricIntervalIntegral
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.InnerProductSpace.Calculus

/-! Lane M250, companion 34 (`statements/ZeroPairingJoin.md`). Smoothness of X155's rotational
reference scalar `ψ(x) = (2π)⁻¹ ∫₀^{2π} Ψ(Rot_u x) du` (§1, first display: "On a fixed small
rotation-invariant collar define ψ ..."). The rotation `(x, u) ↦ Rot_u x` is jointly smooth, so
`ψ` is smooth wherever all rotation orbits stay in the domain of `Ψ`, in particular on the open
collar `thickening r S` when `cthickening r S ⊆ V`. This makes `B_* = (R × ∇ψ + A(ψ) R)/ρ²`
available. On a rotation-invariant open set where `⟨∇Ψ, v⟩` is `L`-Lipschitz,
`‖dΨ - dψ‖ ≤ 2π L` (`norm_fderiv_sub_orbitMean_le`), with no second derivatives. Since
`⟨∇Ψ, v⟩` has zero derivative on `S`, `dψ = dΨ` on `S` (`fderiv_orbitMean_eq_on_leaf`), so
`dψ ≠ 0` on a neighbourhood of `S` ("Shrink so `dψ ≠ 0`"). Inputs of the open
`zeroJoin_fixed_mode`, not used by the proof of 34. -/

public section

namespace QS

open Set Metric
open scoped ContDiff

/-- The rotation is jointly smooth in the point and the angle. -/
theorem contDiff_rotatePoint_uncurry (o e : E3) :
    ContDiff ℝ ∞ fun q : E3 × ℝ => rotatePoint o e q.2 q.1 := by
  unfold rotatePoint rotateVector
  have hc : ContDiff ℝ ∞ fun y : E3 => cross e y := by
    have : (fun y : E3 => cross e y) = fun y => crossLeftCLM e y := by
      funext y; rw [crossLeftCLM_apply]
    rw [this]; exact (crossLeftCLM e).contDiff
  have h1 : ContDiff ℝ ∞ fun q : E3 × ℝ => q.1 - o := contDiff_fst.sub contDiff_const
  have hcos : ContDiff ℝ ∞ fun q : E3 × ℝ => Real.cos q.2 := Real.contDiff_cos.comp contDiff_snd
  have hsin : ContDiff ℝ ∞ fun q : E3 × ℝ => Real.sin q.2 := Real.contDiff_sin.comp contDiff_snd
  exact contDiff_const.add (((hcos.smul h1).add (hsin.smul (hc.comp h1))).add
    (((contDiff_const.sub hcos).mul (h1.inner ℝ contDiff_const)).smul contDiff_const))

/-- **The rotation average is smooth** where all rotation orbits stay in the domain of `Ψ`. -/
theorem contDiffOn_orbitMean {o e : E3} {Ψ : E3 → ℝ} {V U : Set E3} (hΨ : ContDiffOn ℝ ∞ Ψ V)
    (hU : IsOpen U) (horb : ∀ x ∈ U, ∀ u, rotatePoint o e u x ∈ V) :
    ContDiffOn ℝ ∞ (orbitMean o e Ψ) U := by
  have hf : ContDiffOn ℝ ∞ (Function.uncurry fun x u => Ψ (rotatePoint o e u x))
      (U ×ˢ uIcc 0 (2 * Real.pi)) :=
    hΨ.comp (contDiff_rotatePoint_uncurry o e).contDiffOn fun q hq => horb q.1 hq.1 q.2
  have hint := hf.parametric_intervalIntegral (μ := MeasureTheory.volume) hU
  exact hint.const_smul ((2 * Real.pi)⁻¹ : ℝ) |>.congr fun x _ => by
    simp only [orbitMean, smul_eq_mul]

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}

/-- **`ψ` is smooth on every collar inside the band.** -/
theorem ZeroJoinSetting.contDiffOn_orbitMean_collar
    (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) {r : ℝ}
    (hr : cthickening r (leaf V s t₀) ⊆ V) :
    ContDiffOn ℝ ∞ (orbitMean o e Ψ) (thickening r (leaf V s t₀)) := by
  have hSinv : ∀ x ∈ leaf V s t₀, ∀ φ, rotatePoint o e φ x ∈ leaf V s t₀ :=
    rotatePoint_mem_leaf h.action.action h.unit h.action.label_invariant
      (eqOn_of_matchesRotationToAllOrders h.flat)
  exact contDiffOn_orbitMean h.action.primitive.smooth isOpen_thickening fun x hx u =>
    hr (thickening_subset_cthickening r _ (rotatePoint_mem_thickening h.unit hSinv hx u))

/-- **`∇ψ` is close to `∇Ψ`** (first order of "angular integration bounds `Ψ - ψ` ... also after
any fixed number of derivatives"). On an open rotation-invariant `W ⊆ V` where
`g = ⟨∇Ψ, v⟩` is `L`-Lipschitz, `‖dΨ - dψ‖ ≤ 2π L`. With (1), `L = O(F^{1-τ})`. -/
theorem ZeroJoinSetting.norm_fderiv_sub_orbitMean_le
    (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) {W : Set E3} (hW : IsOpen W)
    (hWV : W ⊆ V) (hWinv : ∀ y ∈ W, ∀ u, rotatePoint o e u y ∈ W) {L : ℝ} (hL0 : 0 ≤ L)
    (hL : ∀ y ∈ W, ∀ z ∈ W,
      |inner ℝ (gradient Ψ y) ((K - rotationField o e) y) -
        inner ℝ (gradient Ψ z) ((K - rotationField o e) z)| ≤ L * ‖y - z‖)
    {x : E3} (hx : x ∈ W) :
    ‖fderiv ℝ Ψ x - fderiv ℝ (orbitMean o e Ψ) x‖ ≤ 2 * Real.pi * L := by
  have hΨd : DifferentiableAt ℝ Ψ x :=
    (h.action.primitive.smooth.contDiffAt (h.band.label.isOpen.mem_nhds (hWV hx))).differentiableAt
      (by simp)
  have hψ : ContDiffOn ℝ ∞ (orbitMean o e Ψ) W :=
    contDiffOn_orbitMean h.action.primitive.smooth hW fun y hy u => hWV (hWinv y hy u)
  have hψd : DifferentiableAt ℝ (orbitMean o e Ψ) x :=
    (hψ.contDiffAt (hW.mem_nhds hx)).differentiableAt (by simp)
  rw [← fderiv_sub hΨd hψd]
  refine norm_fderiv_le_of_lip' ℝ (by positivity) ?_
  filter_upwards [hW.mem_nhds hx] with y hy
  have H := h.abs_sub_orbitMean_sub_le (x := y) (y := x) (fun u => hWV (hWinv y hy u))
    (fun u => hWV (hWinv x hx u)) (L := L) fun t => by
      have := hL _ (hWinv y hy t) _ (hWinv x hx t)
      rwa [← dist_eq_norm, dist_rotatePoint h.unit, dist_eq_norm] at this
  rw [Real.norm_eq_abs]
  calc |(Ψ y - orbitMean o e Ψ y) - (Ψ x - orbitMean o e Ψ x)| ≤ 2 * Real.pi * (L * ‖y - x‖) := H
    _ = 2 * Real.pi * L * ‖y - x‖ := by ring

/-- `g = ⟨∇Ψ, v⟩` is smooth on `V` and has zero derivative on the joining leaf. -/
theorem ZeroJoinSetting.contDiffOn_primitive_departure
    (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ContDiffOn ℝ ∞ (fun y => inner ℝ (gradient Ψ y) ((K - rotationField o e) y)) V :=
  (contDiffOn_gradient h.action.primitive.smooth h.band.label.isOpen).inner ℝ
    h.contDiffOn_departure

theorem ZeroJoinSetting.fderiv_primitive_departure_eq_zero
    (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ∀ x ∈ leaf V s t₀,
      fderiv ℝ (fun y => inner ℝ (gradient Ψ y) ((K - rotationField o e) y)) x = 0 := by
  intro x hx
  have hV : IsOpen V := h.band.label.isOpen
  have hgr : DifferentiableAt ℝ (gradient Ψ) x :=
    ((contDiffOn_gradient h.action.primitive.smooth hV).contDiffAt
      (hV.mem_nhds hx.1)).differentiableAt (by simp)
  have hvd : DifferentiableAt ℝ (K - rotationField o e) x :=
    (h.contDiffOn_departure.contDiffAt (hV.mem_nhds hx.1)).differentiableAt (by simp)
  rw [(hgr.hasFDerivAt.inner ℝ hvd.hasFDerivAt).fderiv]
  ext w
  simp only [ContinuousLinearMap.comp_apply, ContinuousLinearMap.prod_apply, fderivInnerCLM_apply,
    h.fderiv_departure_eq_zero x hx, Pi.sub_apply, eqOn_of_matchesRotationToAllOrders h.flat hx,
    sub_self, zero_apply, inner_zero_right, add_zero]

/-- **`dψ = dΨ` on the joining leaf.** Hence `∇ψ = ∇Ψ = a(t₀) ∇s ≠ 0` there. -/
theorem ZeroJoinSetting.fderiv_orbitMean_eq_on_leaf
    (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) {r : ℝ} (hr0 : 0 < r)
    (hr : cthickening r (leaf V s t₀) ⊆ V) :
    ∀ x ∈ leaf V s t₀, fderiv ℝ (orbitMean o e Ψ) x = fderiv ℝ Ψ x := by
  intro x hx
  set S := leaf V s t₀ with hSdef
  set g := fun y => inner ℝ (gradient Ψ y) ((K - rotationField o e) y) with hgdef
  have hV : IsOpen V := h.band.label.isOpen
  have hSinv : ∀ y ∈ S, ∀ φ, rotatePoint o e φ y ∈ S :=
    rotatePoint_mem_leaf h.action.action h.unit h.action.label_invariant
      (eqOn_of_matchesRotationToAllOrders h.flat)
  have hg := h.contDiffOn_primitive_departure
  have hxt : x ∈ thickening r S := self_subset_thickening hr0 S hx
  have hΨd : DifferentiableAt ℝ Ψ x :=
    (h.action.primitive.smooth.contDiffAt (hV.mem_nhds hx.1)).differentiableAt (by simp)
  have hψd : DifferentiableAt ℝ (orbitMean o e Ψ) x :=
    ((h.contDiffOn_orbitMean_collar hr).contDiffAt (isOpen_thickening.mem_nhds hxt)).differentiableAt
      (by simp)
  have hbound : ∀ η > 0, ‖fderiv ℝ Ψ x - fderiv ℝ (orbitMean o e Ψ) x‖ ≤ 2 * Real.pi * η := by
    intro η hη
    have hc1 : ContinuousOn (fun y => ‖fderiv ℝ g y‖) V :=
      (hg.continuousOn_fderiv_of_isOpen hV (by simp)).norm
    set U := V ∩ (fun y => ‖fderiv ℝ g y‖) ⁻¹' Set.Iio η with hUdef
    have hUo : IsOpen U := hc1.isOpen_inter_preimage hV isOpen_Iio
    have hSU : S ⊆ U := fun y hy => ⟨hy.1, by
      simp only [Set.mem_preimage, Set.mem_Iio, hgdef]
      rw [h.fderiv_primitive_departure_eq_zero y hy, norm_zero]; exact hη⟩
    obtain ⟨δ, hδ, hδU⟩ := (h.band.label.compact t₀ h.mem).exists_cthickening_subset_open hUo hSU
    rw [← fderiv_sub hΨd hψd]
    refine norm_fderiv_le_of_lip' ℝ (by positivity) ?_
    filter_upwards [ball_mem_nhds x (lt_min hδ hr0)] with y hy
    have hyx : dist y x < min δ r := hy
    have hyt : y ∈ thickening r S :=
      mem_thickening_iff.2 ⟨x, hx, lt_of_lt_of_le hyx (min_le_right _ _)⟩
    have horb : ∀ z ∈ thickening r S, ∀ u, rotatePoint o e u z ∈ V := fun z hz u =>
      hr (thickening_subset_cthickening r S (rotatePoint_mem_thickening h.unit hSinv hz u))
    have hL : ∀ t, |g (rotatePoint o e t y) - g (rotatePoint o e t x)| ≤ η * ‖y - x‖ := by
      intro t
      set z := rotatePoint o e t x
      have hzS : z ∈ S := hSinv x hx t
      have hball : Metric.ball z δ ⊆ U := fun w hw =>
        hδU (thickening_subset_cthickening δ S (mem_thickening_iff.2 ⟨z, hzS, hw⟩))
      have hyz : rotatePoint o e t y ∈ Metric.ball z δ := by
        rw [Metric.mem_ball, dist_rotatePoint h.unit]
        exact lt_of_lt_of_le hyx (min_le_left _ _)
      have hmv := Convex.norm_image_sub_le_of_norm_fderiv_le (f := g) (C := η)
        (fun w hw => (hg.contDiffAt (hV.mem_nhds (hball hw).1)).differentiableAt (by simp))
        (fun w hw => (hball hw).2.le) (convex_ball z δ) (Metric.mem_ball_self hδ) hyz
      rw [Real.norm_eq_abs, ← dist_eq_norm, dist_rotatePoint h.unit, dist_eq_norm] at hmv
      exact hmv
    have H := h.abs_sub_orbitMean_sub_le (x := y) (y := x) (horb y hyt) (horb x hxt) (L := η) hL
    rw [Real.norm_eq_abs]
    calc |(Ψ y - orbitMean o e Ψ y) - (Ψ x - orbitMean o e Ψ x)| ≤ 2 * Real.pi * (η * ‖y - x‖) := H
      _ = 2 * Real.pi * η * ‖y - x‖ := by ring
  have hzero : ‖fderiv ℝ Ψ x - fderiv ℝ (orbitMean o e Ψ) x‖ = 0 := by
    refine le_antisymm ?_ (norm_nonneg _)
    by_contra hpos
    push Not at hpos
    have := hbound (‖fderiv ℝ Ψ x - fderiv ℝ (orbitMean o e Ψ) x‖ / (4 * Real.pi))
      (by positivity)
    have hπ : 0 < Real.pi := Real.pi_pos
    have : 2 * Real.pi * (‖fderiv ℝ Ψ x - fderiv ℝ (orbitMean o e Ψ) x‖ / (4 * Real.pi)) =
        ‖fderiv ℝ Ψ x - fderiv ℝ (orbitMean o e Ψ) x‖ / 2 := by field_simp; ring
    linarith
  rw [norm_eq_zero, sub_eq_zero] at hzero
  exact hzero.symm

/-- **`∇ψ ≠ 0` on a neighbourhood of the joining leaf** (X155 §1: "Shrink so `dψ ≠ 0`"). -/
theorem ZeroJoinSetting.exists_fderiv_orbitMean_ne_zero
    (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) {r : ℝ} (hr0 : 0 < r)
    (hr : cthickening r (leaf V s t₀) ⊆ V) :
    ∃ U : Set E3, IsOpen U ∧ leaf V s t₀ ⊆ U ∧ U ⊆ thickening r (leaf V s t₀) ∧
      ∀ y ∈ U, fderiv ℝ (orbitMean o e Ψ) y ≠ 0 := by
  set S := leaf V s t₀
  have hψ := h.contDiffOn_orbitMean_collar hr
  have hc : ContinuousOn (fun y => fderiv ℝ (orbitMean o e Ψ) y) (thickening r S) :=
    hψ.continuousOn_fderiv_of_isOpen isOpen_thickening (by simp)
  refine ⟨thickening r S ∩ (fun y => fderiv ℝ (orbitMean o e Ψ) y) ⁻¹' {0}ᶜ,
    hc.isOpen_inter_preimage isOpen_thickening isOpen_compl_singleton,
    fun x hx => ⟨self_subset_thickening hr0 S hx, ?_⟩, fun y hy => hy.1, fun y hy => hy.2⟩
  simp only [Set.mem_preimage, Set.mem_compl_iff, Set.mem_singleton_iff]
  rw [h.fderiv_orbitMean_eq_on_leaf hr0 hr x hx]
  intro h0
  have hg : gradient Ψ x ≠ 0 := by
    rw [h.action.speed x hx.1, hx.2]
    exact smul_ne_zero h.speed_ne_zero (h.band.label.regular x hx.1)
  apply hg
  rw [gradient, h0, map_zero]

end QS
