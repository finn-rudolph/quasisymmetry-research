module

public import QS.Proofs.ZeroJoinEstimates
public import QS.Defs.ActionAverage
import QS.Proofs.ZeroJoinFacts
import QS.Proofs.ZeroJoinAverage
import QS.Proofs.ZeroJoinReference
import QS.Proofs.ZeroJoinShrink
import QS.Proofs.ZeroJoinStrain
import QS.Proofs.AngularDefectBand
import QS.Proofs.AngularDefectCurrent
import QS.Proofs.AngularDefectFlow
import QS.Proofs.PropagateFlat
import QS.Proofs.PropagateFlow
import QS.Proofs.ZeroJoinTorus
import QS.Proofs.ZeroJoinSlab
import QS.Lib.FrenetCross
import QS.Lib.Vector3
import QS.Lib.LevelDeriv
import Mathlib.Analysis.Calculus.ContDiff.Basic
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.ContDiff.FTaylorSeries
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Analysis.Calculus.ParametricIntervalIntegral
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Order.Compact
import Mathlib.Topology.MetricSpace.Thickening
import Mathlib.Tactic.FieldSimp

/-! Lane M316, A4 (`statements/IsodynamicJoinInputs.md`). Companion 34's lemmas about
`ZeroJoinSetting` from `ZeroJoinFacts`, `ZeroJoinAverage`, `ZeroJoinReference`, `ZeroJoinShrink`
and `ZeroJoinStrain` (revision 6931591), restated for `JoinSetting`. The text is 34's, extracted
by line range and with the structure renamed (`swarm/M316/NOTES.md`, "Copies").

`JoinSetting` is `ZeroJoinSetting` without `leaves` (angular leaves on the whole band, false at
an isodynamic join) and without `pairing_zero`, with the speed `a t₀ ≠ 0` as a field: at zero
pairing it is `no_common_zero`, at nonzero pairing M287 A2. The readers of `leaves` through 03
change as X318 result, "A4 without angular variation on S", proposes:
* `strain_eq` uses `lie_eq_of_band`, which needs no leaf variation;
* `defect_transport` holds where `∇Ψ ≠ 0`, i.e. off zero speed, by the regular branch of
  `fderiv_parallelCurrentCoeff_comp` (`fderiv_parallelCurrentCoeff_regular`);
* `smooth_defect` (in `JoinInputsMeridian`) is `contDiffOn_currentDefect`. -/

public section

namespace QS

open Set Metric

/-- The hypotheses of 34 at one joining leaf, without angular leaves and at any pairing. -/
structure JoinSetting (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (o e : E3) (t₀ : ℝ) :
    Prop where
  band : IsRegularBand V B p s I
  action : IsRegularAngularAction V B s I Φ K Ψ A a
  unit : ‖e‖ = 1
  mem : t₀ ∈ I
  speed : a t₀ ≠ 0
  flat : MatchesRotationToAllOrders (leaf V s t₀) K o e

/-- 34's setting is a special case. -/
theorem ZeroJoinSetting.toJoinSetting {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}
    (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) :
    JoinSetting V B p s I Φ K Ψ A a o e t₀ :=
  ⟨h.band, h.action, h.unit, h.mem, h.speed_ne_zero, h.flat⟩

section Facts

open scoped ContDiff

namespace JoinSetting

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}

/-- The phase speed does not vanish at the joining leaf. -/
theorem speed_ne_zero (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) : a t₀ ≠ 0 :=
  h.speed

/-- The joining leaf avoids the rotation axis. -/
theorem rotationField_ne_zero (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ∀ x ∈ leaf V s t₀, rotationField o e x ≠ 0 := fun x hx =>
  eqOn_of_matchesRotationToAllOrders h.flat hx ▸ h.action.action.nonzero x hx.1

/-- The departure is smooth on the band. -/
theorem contDiffOn_departure (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ContDiffOn ℝ ∞ (K - rotationField o e) V :=
  h.action.action.generator_smooth.sub (contDiff_rotationField o e).contDiffOn

/-- Order one of the flat agreement: `D(K - R) = 0` on the joining leaf. -/
theorem fderiv_departure_eq_zero (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ∀ x ∈ leaf V s t₀, fderiv ℝ (K - rotationField o e) x = 0 := by
  intro x hx
  ext w : 1
  have h1 := congrArg (fun L => L (fun _ => w)) (h.flat x hx 1)
  simpa only [iteratedFDeriv_one_apply, zero_apply] using h1

/-- The departure and its derivative are small on a neighbourhood of the joining leaf. -/
theorem departure_small_near_leaf (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) {η : ℝ}
    (hη : 0 < η) : ∃ U : Set E3, IsOpen U ∧ leaf V s t₀ ⊆ U ∧ U ⊆ V ∧
      ∀ y ∈ U, ‖(K - rotationField o e) y‖ < η ∧ ‖fderiv ℝ (K - rotationField o e) y‖ < η := by
  have hV : IsOpen V := h.band.label.isOpen
  have hv := h.contDiffOn_departure
  have hc0 : ContinuousOn (fun y => ‖(K - rotationField o e) y‖) V := hv.continuousOn.norm
  have hc1 : ContinuousOn (fun y => ‖fderiv ℝ (K - rotationField o e) y‖) V :=
    (hv.continuousOn_fderiv_of_isOpen hV (by simp)).norm
  have hU0 := hc0.isOpen_inter_preimage hV isOpen_Iio (t := Iio η)
  have hU1 := hc1.isOpen_inter_preimage hV isOpen_Iio (t := Iio η)
  have hS0 : ∀ x ∈ leaf V s t₀, ‖(K - rotationField o e) x‖ < η := fun x hx => by
    rw [Pi.sub_apply, eqOn_of_matchesRotationToAllOrders h.flat hx, sub_self, norm_zero]
    exact hη
  have hS1 : ∀ x ∈ leaf V s t₀, ‖fderiv ℝ (K - rotationField o e) x‖ < η := fun x hx => by
    rw [h.fderiv_departure_eq_zero x hx, norm_zero]
    exact hη
  refine ⟨_, hU0.inter hU1, fun x hx => ⟨⟨hx.1, hS0 x hx⟩, ⟨hx.1, hS1 x hx⟩⟩,
    fun x hx => hx.1.1, fun y hy => ⟨hy.1.2, hy.2.2⟩⟩

end JoinSetting

end Facts

section Average

open Real

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}

/-- Along the rotation orbit, `d/du Ψ(T_u x) = -⟨∇Ψ, v⟩(T_u x)`. -/
theorem JoinSetting.hasDerivAt_primitive_rotate
    (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) {x : E3} {u : ℝ}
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
theorem JoinSetting.abs_sub_orbitMean_le (h : JoinSetting V B p s I Φ K Ψ A a o e t₀)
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

/-- **`Ψ - ψ` has small variation** (first order of "angular integration bounds `Ψ - ψ` ... also
after any fixed number of derivatives"). If `g = ⟨∇Ψ, v⟩` varies by at most `L |x - y|`
between corresponding points `T_t x`, `T_t y` of the two orbits (e.g. `g` is `L`-Lipschitz on
a set containing both orbits, as `T_t` is an isometry), then
`|(Ψ - ψ)(x) - (Ψ - ψ)(y)| ≤ 2π L |x - y|`. -/
theorem JoinSetting.abs_sub_orbitMean_sub_le
    (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) {x y : E3}
    (hx : ∀ u, rotatePoint o e u x ∈ V) (hy : ∀ u, rotatePoint o e u y ∈ V) {L : ℝ}
    (hL : ∀ t, |inner ℝ (gradient Ψ (rotatePoint o e t x))
        ((K - rotationField o e) (rotatePoint o e t x)) -
      inner ℝ (gradient Ψ (rotatePoint o e t y))
        ((K - rotationField o e) (rotatePoint o e t y))| ≤ L * ‖x - y‖) :
    |(Ψ x - orbitMean o e Ψ x) - (Ψ y - orbitMean o e Ψ y)| ≤ 2 * π * (L * ‖x - y‖) := by
  set D := fun z u => Ψ (rotatePoint o e u z) - Ψ z with hD
  have hdx := fun u => h.hasDerivAt_primitive_rotate (hx u)
  have hdy := fun u => h.hasDerivAt_primitive_rotate (hy u)
  have hLy : 0 ≤ L * ‖x - y‖ := (abs_nonneg _).trans (hL 0)
  -- the difference of the two increments over `[0, u]`
  have hseg : ∀ u ∈ Icc 0 (2 * π), ‖D x u - D y u‖ ≤ L * ‖x - y‖ * (2 * π) := by
    intro u hu
    have hmv := norm_image_sub_le_of_norm_deriv_le_segment' (a := 0) (b := 2 * π)
      (f := fun t => Ψ (rotatePoint o e t x) - Ψ (rotatePoint o e t y)) (C := L * ‖x - y‖)
      (fun t _ => ((hdx t).sub (hdy t)).hasDerivWithinAt)
      (fun t _ => by rw [Real.norm_eq_abs, neg_sub_neg, abs_sub_comm]; exact hL t) u hu
    simp only [rotatePoint_zero] at hmv
    have e1 : D x u - D y u = Ψ (rotatePoint o e u x) - Ψ (rotatePoint o e u y) - (Ψ x - Ψ y) := by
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


end Average

section Reference

open scoped ContDiff

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}

/-- **`ψ` is smooth on every collar inside the band.** -/
theorem JoinSetting.contDiffOn_orbitMean_collar
    (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) {r : ℝ}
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
theorem JoinSetting.norm_fderiv_sub_orbitMean_le
    (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) {W : Set E3} (hW : IsOpen W)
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
theorem JoinSetting.contDiffOn_primitive_departure
    (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ContDiffOn ℝ ∞ (fun y => inner ℝ (gradient Ψ y) ((K - rotationField o e) y)) V :=
  (contDiffOn_gradient h.action.primitive.smooth h.band.label.isOpen).inner ℝ
    h.contDiffOn_departure

theorem JoinSetting.fderiv_primitive_departure_eq_zero
    (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) :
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
theorem JoinSetting.fderiv_orbitMean_eq_on_leaf
    (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) {r : ℝ} (hr0 : 0 < r)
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
theorem JoinSetting.exists_fderiv_orbitMean_ne_zero
    (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) {r : ℝ} (hr0 : 0 < r)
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


end Reference

section Shrink

open Real Filter Topology

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}

/-- Near `t₀` the radial primitive is injective. -/
theorem JoinSetting.exists_radial_injOn (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ∃ δ > 0, ∃ ψr : ℝ → ℝ, (∀ x ∈ V, Ψ x = ψr (s x)) ∧ InjOn ψr (ball t₀ δ) := by
  obtain ⟨ψr, -, hψd, hΨ⟩ := h.action.radial
  have hI : I ∈ 𝓝 t₀ := h.band.label.interval_open.mem_nhds h.mem
  have ha : ContinuousAt a t₀ := h.action.speed_smooth.continuousOn.continuousAt hI
  have hev : ∀ᶠ t in 𝓝 t₀, t ∈ I ∧ a t ≠ 0 :=
    (Filter.eventually_of_mem hI fun t ht => ht).and (ha.eventually_ne h.speed_ne_zero)
  obtain ⟨δ, hδ, hball⟩ := Metric.eventually_nhds_iff.1 hev
  refine ⟨δ, hδ, ψr, hΨ, fun t₁ ht₁ t₂ ht₂ heq => ?_⟩
  by_contra hne
  have key : ∀ u w : ℝ, u ∈ ball t₀ δ → w ∈ ball t₀ δ → u < w → ψr u = ψr w → False := by
    intro u w hu hw huw hψ
    have hsub : Icc u w ⊆ ball t₀ δ := (convex_ball t₀ δ).ordConnected.out hu hw
    have hd : ∀ y ∈ Icc u w, HasDerivAt ψr (a y) y := fun y hy => hψd y (hball (hsub hy)).1
    obtain ⟨ξ, hξ, hξ0⟩ := exists_hasDerivAt_eq_zero huw
      (fun y hy => (hd y hy).continuousAt.continuousWithinAt) hψ
      (fun y hy => hd y (Ioo_subset_Icc_self hy))
    exact (hball (hsub (Ioo_subset_Icc_self hξ))).2 hξ0
  rcases lt_or_gt_of_ne hne with hlt | hlt
  · exact key t₁ t₂ ht₁ ht₂ hlt heq
  · exact key t₂ t₁ ht₂ ht₁ hlt heq.symm

/-- **The level `ψ = c` near `S` is `S`.** -/
theorem JoinSetting.orbitMean_level (h : JoinSetting V B p s I Φ K Ψ A a o e t₀)
    {c : ℝ} (hc : ∀ x ∈ leaf V s t₀, Ψ x = c) :
    ∃ r₀ > 0, cthickening r₀ (leaf V s t₀) ⊆ V ∧
      ∀ x ∈ cthickening r₀ (leaf V s t₀), orbitMean o e Ψ x = c → x ∈ leaf V s t₀ := by
  set S := leaf V s t₀ with hSdef
  have hV : IsOpen V := h.band.label.isOpen
  have hSinv : ∀ x ∈ S, ∀ φ, rotatePoint o e φ x ∈ S := rotatePoint_mem_leaf h.action.action
    h.unit h.action.label_invariant (eqOn_of_matchesRotationToAllOrders h.flat)
  obtain ⟨δ, hδ, ψr, hΨ, hinj⟩ := h.exists_radial_injOn
  have hscont : ContinuousOn s V := h.band.label.smooth.continuousOn
  have hU : IsOpen (V ∩ s ⁻¹' ball t₀ δ) := hscont.isOpen_inter_preimage hV isOpen_ball
  have hSU : S ⊆ V ∩ s ⁻¹' ball t₀ δ := fun x hx => ⟨hx.1, by
    simp only [mem_preimage, hx.2, mem_ball, dist_self, hδ]⟩
  obtain ⟨r₀, hr₀, hr₀U⟩ :=
    (h.band.label.compact t₀ h.mem).exists_cthickening_subset_open hU hSU
  refine ⟨r₀, hr₀, fun x hx => (hr₀U hx).1, fun x hx hψ => ?_⟩
  by_contra hxS
  -- the rotation orbit of `x` stays in the thickening and off `S`
  have horb : ∀ u, rotatePoint o e u x ∈ cthickening r₀ S := fun u =>
    rotatePoint_mem_cthickening h.unit hSinv hx u
  have hoff : ∀ u, rotatePoint o e u x ∉ S := by
    intro u hu
    apply hxS
    have := hSinv _ hu (-u)
    rwa [← rotatePoint_add h.unit, neg_add_cancel, rotatePoint_zero] at this
  have hc0 : ψr t₀ = c := by
    obtain ⟨y, hyV, hyt⟩ := h.band.label.image_eq.symm ▸ h.mem
    rw [← hc y ⟨hyV, hyt⟩, hΨ y hyV, hyt]
  -- `Ψ - c` along the orbit never vanishes
  set g : ℝ → ℝ := fun u => Ψ (rotatePoint o e u x) - c with hg
  have hne : ∀ u, g u ≠ 0 := by
    intro u hu
    have hyU := hr₀U (horb u)
    have hy := hΨ _ hyU.1
    have : ψr (s (rotatePoint o e u x)) = ψr t₀ := by
      rw [← hy, hc0]; exact sub_eq_zero.1 hu
    have hst := hinj hyU.2 (mem_ball_self hδ) this
    exact hoff u ⟨hyU.1, hst⟩
  have hΨT : Continuous fun u => Ψ (rotatePoint o e u x) :=
    h.action.primitive.smooth.continuousOn.comp_continuous
      (continuous_rotatePoint_angle o e x) fun u => (hr₀U (horb u)).1
  have hgc : Continuous g := hΨT.sub continuous_const
  -- one strict sign on `[0, 2π]`
  have hsign : (∀ u, 0 < g u) ∨ (∀ u, g u < 0) := by
    rcases lt_or_gt_of_ne (hne 0) with h0 | h0
    · right
      intro u
      by_contra hu
      push Not at hu
      obtain ⟨w, -, hw⟩ := intermediate_value_uIcc (a := 0) (b := u) hgc.continuousOn
        (show (0 : ℝ) ∈ uIcc (g 0) (g u) from mem_uIcc.2 (Or.inl ⟨h0.le, hu⟩))
      exact hne w hw
    · left
      intro u
      by_contra hu
      push Not at hu
      obtain ⟨w, -, hw⟩ := intermediate_value_uIcc (a := 0) (b := u) hgc.continuousOn
        (show (0 : ℝ) ∈ uIcc (g 0) (g u) from mem_uIcc.2 (Or.inr ⟨hu, h0.le⟩))
      exact hne w hw
  have hmean : orbitMean o e Ψ x - c = (2 * π)⁻¹ * ∫ u in (0 : ℝ)..2 * π, g u := by
    simp only [hg]
    rw [intervalIntegral.integral_sub (hΨT.intervalIntegrable _ _) intervalIntegrable_const,
      intervalIntegral.integral_const, smul_eq_mul, sub_zero, orbitMean, mul_sub, ← mul_assoc,
      inv_mul_cancel₀ (ne_of_gt two_pi_pos), one_mul]
  rw [hψ, sub_self] at hmean
  have hpos : (0 : ℝ) < 2 * π := two_pi_pos
  rcases hsign with hp | hn
  · have := intervalIntegral.intervalIntegral_pos_of_pos_on (hgc.intervalIntegrable _ _)
      (fun u _ => hp u) hpos
    have : (0 : ℝ) < (2 * π)⁻¹ * ∫ u in (0 : ℝ)..2 * π, g u := by positivity
    linarith
  · have := intervalIntegral.intervalIntegral_pos_of_pos_on (f := fun u => -g u)
      ((hgc.neg).intervalIntegrable 0 (2 * π)) (fun u _ => neg_pos.2 (hn u)) hpos
    rw [intervalIntegral.integral_neg] at this
    have : (0 : ℝ) < (2 * π)⁻¹ * -∫ u in (0 : ℝ)..2 * π, g u := by positivity
    linarith

/-- **The slabs shrink to `S`.** For every small collar radius and either side, the slabs
`D_ε` lie in any given open neighbourhood of `S` once `ε` is small. -/
theorem JoinSetting.joinSlab_subset (h : JoinSetting V B p s I Φ K Ψ A a o e t₀)
    {c : ℝ} (hc : ∀ x ∈ leaf V s t₀, Ψ x = c) :
    ∃ r₀ > 0, cthickening r₀ (leaf V s t₀) ⊆ V ∧ ∀ r ∈ Ioc 0 r₀, ∀ τ : ℝ,
      (τ = 1 ∨ τ = -1) → ∀ U : Set E3, IsOpen U → leaf V s t₀ ⊆ U →
        ∃ ε₁ > 0, ∀ ε ∈ Ioc 0 ε₁, joinSlab (leaf V s t₀) o e Ψ c r τ ε ⊆ U := by
  set S := leaf V s t₀ with hSdef
  obtain ⟨r₁, hr₁, hr₁V, hlevel⟩ := h.orbitMean_level hc
  have hSinv : ∀ x ∈ S, ∀ φ, rotatePoint o e φ x ∈ S := rotatePoint_mem_leaf h.action.action
    h.unit h.action.label_invariant (eqOn_of_matchesRotationToAllOrders h.flat)
  have hcont := continuousOn_orbitMean h.unit h.action.primitive.smooth.continuousOn hSinv hr₁V
  refine ⟨r₁ / 2, by positivity, (cthickening_mono (by linarith) S).trans hr₁V,
    fun r hr τ hτ U hUo hSU => ?_⟩
  have hsub : cthickening r S ⊆ thickening r₁ S :=
    cthickening_subset_thickening' hr₁ (by linarith [hr.2]) S
  have hτ1 : |τ| = 1 := by rcases hτ with rfl | rfl <;> simp
  set C' := cthickening r S ∩ Uᶜ with hC'
  have hC'c : IsCompact C' :=
    (h.band.label.compact t₀ h.mem).cthickening.inter_right hUo.isClosed_compl
  rcases C'.eq_empty_or_nonempty with hem | hne
  · refine ⟨1, one_pos, fun ε _ x hx => ?_⟩
    by_contra hxU
    have : x ∈ C' := ⟨hx.1, hxU⟩
    rw [hem] at this
    exact this
  · have hgc : ContinuousOn (fun x => |orbitMean o e Ψ x - c|) C' :=
      ((hcont.mono fun x (hx : x ∈ C') => hsub hx.1).sub continuousOn_const).abs
    obtain ⟨x₁, hx₁, hmin⟩ := hC'c.exists_isMinOn hne hgc
    have hm : 0 < |orbitMean o e Ψ x₁ - c| := by
      refine abs_pos.2 fun h0 => hx₁.2 (hSU (hlevel x₁ ?_ (sub_eq_zero.1 h0)))
      exact cthickening_mono (by linarith [hr.2]) S hx₁.1
    refine ⟨|orbitMean o e Ψ x₁ - c| / 2, by positivity, fun ε hε x hx => ?_⟩
    by_contra hxU
    have hle : |orbitMean o e Ψ x₁ - c| ≤ |orbitMean o e Ψ x - c| := hmin ⟨hx.1, hxU⟩
    have h1 : |orbitMean o e Ψ x - c| ≤ ε := by
      have := abs_le.2 ⟨by linarith [hx.2.1, hε.1], hx.2.2⟩
      rwa [abs_mul, hτ1, one_mul] at this
    linarith [hε.2]


end Shrink

section Strain

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}

theorem JoinSetting.fderiv_departure (h : JoinSetting V B p s I Φ K Ψ A a o e t₀)
    {x : E3} (hx : x ∈ V) :
    fderiv ℝ (K - rotationField o e) x = fderiv ℝ K x - crossLeftCLM e := by
  have hKd : DifferentiableAt ℝ K x :=
    (h.action.action.generator_smooth.contDiffAt
      (h.band.label.isOpen.mem_nhds hx)).differentiableAt (by simp)
  rw [fderiv_sub hKd (hasFDerivAt_rotationField o e x).differentiableAt,
    (hasFDerivAt_rotationField o e x).fderiv]

/-- **Exact strain identity.** `(𝓛_v g)(B, w) = -h dΨ(w)` on `V`. -/
theorem JoinSetting.strain_eq (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ∀ x ∈ V, ∀ w : E3,
      inner ℝ (fderiv ℝ (K - rotationField o e) x (B x)) w +
          inner ℝ (B x) (fderiv ℝ (K - rotationField o e) x w) =
        -currentDefect B Φ x * fderiv ℝ Ψ x w := by
  intro x hx w
  have hlie := lie_eq_of_band h.band h.action hx w
  have hcomm := h.action.commute x hx
  rw [VectorField.lieBracket, sub_eq_zero] at hcomm
  simp only [lieMagneticForm] at hlie
  rw [hcomm] at hlie
  rw [h.fderiv_departure hx]
  simp only [sub_apply, crossLeftCLM_apply, inner_sub_left, inner_sub_right]
  linarith [inner_cross_add_inner_cross e (B x) w]

/-- **The departure is divergence free.** -/
theorem JoinSetting.divergence_departure (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ∀ x ∈ V, divergence (K - rotationField o e) x = 0 := by
  intro x hx
  have hK := h.action.solenoidal x hx
  have hR := divergence_rotationField o e x
  simp only [divergence, partialDeriv] at hK hR ⊢
  rw [h.fderiv_departure hx]
  have hR' : ∑ i : Fin 3, (crossLeftCLM e) (EuclideanSpace.single i 1) i = 0 := by
    rw [← hR]
    simp only [(hasFDerivAt_rotationField o e x).fderiv]
  simp only [sub_apply, PiLp.sub_apply, Finset.sum_sub_distrib, hK, hR',
    sub_zero]

/-- **The defect is transported by `B`** where `∇Ψ ≠ 0`, i.e. off zero speed. This is
`defect_transport_of_band` with only the regular branch of `fderiv_parallelCurrentCoeff_comp`:
the orbit keeps the label, hence the speed. -/
theorem JoinSetting.defect_transport (h : JoinSetting V B p s I Φ K Ψ A a o e t₀)
    {x : E3} (hx : x ∈ V) (hg : gradient Ψ x ≠ 0) :
    fderiv ℝ (currentDefect B Φ) x (B x) = 0 := by
  have hB := h.band
  have hR := h.action
  have hV := hB.label.isOpen
  have hΦ := hR.action
  have hE := hB.equilibrium
  have hlam := hE.contDiffOn_parallelCurrentCoeff
  have ha : a (s x) ≠ 0 := fun h0 => hg (by rw [hR.speed x hx, h0, zero_smul])
  have hcomp : ∀ v, fderiv ℝ (parallelCurrentCoeff B) (Φ v x) (B (Φ v x)) =
      fderiv ℝ (parallelCurrentCoeff B) x (B x) := by
    intro v
    have hz := hΦ.mem hx v
    have hzt : s (Φ v x) = s x := hR.label_invariant x hx v
    have ha' : a (s (Φ v x)) ≠ 0 := by rwa [hzt]
    rw [fderiv_parallelCurrentCoeff_regular hB hR hz ha',
      fderiv_parallelCurrentCoeff_regular hB hR hx ha]
    have hPeq := level_deriv_eq hV hB.label.smooth hB.label.regular
      (fun y hy => hE.differentiableAt_pressure hy) (pressure_level_const hB) hz hx hzt
    have hFd : DifferentiableAt ℝ (strengthSq B) (Φ v x) :=
      differentiableAt_of_contDiffOn hE.contDiffOn_strengthSq hV hz
    have hBF : fderiv ℝ (strengthSq B) (Φ v x) (B (Φ v x)) =
        fderiv ℝ (strengthSq B) x (B x) := by
      rw [← hR.field_invariant x hx v]
      exact hΦ.fderiv_invariant hV (fun z hz => hR.strength_invariant z hz v) hx hFd (B x)
    rw [hPeq, pairing_comp hR hx v, hzt, hR.strength_invariant x hx v, hBF]
  have hmean : fderiv ℝ (actionMean Φ (parallelCurrentCoeff B)) x (B x) =
      fderiv ℝ (parallelCurrentCoeff B) x (B x) := by
    rw [hΦ.fderiv_actionMean hV hlam hx]
    have : ∀ v, fderiv ℝ (parallelCurrentCoeff B) (Φ v x) (fderiv ℝ (Φ v) x (B x)) =
        fderiv ℝ (parallelCurrentCoeff B) x (B x) := fun v => by
      rw [hR.field_invariant x hx v, hcomp v]
    simp_rw [this]
    rw [intervalIntegral.integral_const, smul_eq_mul, sub_zero]
    have hpi : (2 * Real.pi) ≠ 0 := by positivity
    field_simp
  have dm := differentiableAt_of_contDiffOn (hΦ.contDiffOn_actionMean hV hlam) hV hx
  have dl := differentiableAt_of_contDiffOn hlam hV hx
  have : currentDefect B Φ = fun y =>
      actionMean Φ (parallelCurrentCoeff B) y - parallelCurrentCoeff B y := rfl
  rw [this, fderiv_fun_sub dm dl, sub_apply, hmean, sub_self]

/-- **The defect is controlled by `Dv`**: `|h| |∇Ψ|² ≤ 2 |B| |Dv| |∇Ψ|`. -/
theorem JoinSetting.abs_defect_mul_le (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ∀ x ∈ V, |currentDefect B Φ x| * ‖gradient Ψ x‖ ^ 2 ≤
      2 * ‖B x‖ * ‖fderiv ℝ (K - rotationField o e) x‖ * ‖gradient Ψ x‖ := by
  intro x hx
  set g := gradient Ψ x
  set L := fderiv ℝ (K - rotationField o e) x
  have hs := h.strain_eq x hx g
  rw [fderiv_eq_inner_gradient, real_inner_self_eq_norm_sq] at hs
  have h1 : |inner ℝ (L (B x)) g| ≤ ‖L‖ * ‖B x‖ * ‖g‖ :=
    (abs_real_inner_le_norm _ _).trans
      (mul_le_mul_of_nonneg_right (L.le_opNorm _) (norm_nonneg _))
  have h2 : |inner ℝ (B x) (L g)| ≤ ‖B x‖ * (‖L‖ * ‖g‖) :=
    (abs_real_inner_le_norm _ _).trans
      (mul_le_mul_of_nonneg_left (L.le_opNorm _) (norm_nonneg _))
  have h3 : |currentDefect B Φ x| * ‖g‖ ^ 2 = |inner ℝ (L (B x)) g + inner ℝ (B x) (L g)| := by
    rw [hs, abs_mul, abs_neg, abs_of_nonneg (sq_nonneg ‖g‖)]
  rw [h3]
  calc |inner ℝ (L (B x)) g + inner ℝ (B x) (L g)|
      ≤ |inner ℝ (L (B x)) g| + |inner ℝ (B x) (L g)| := abs_add_le _ _
    _ ≤ ‖L‖ * ‖B x‖ * ‖g‖ + ‖B x‖ * (‖L‖ * ‖g‖) := add_le_add h1 h2
    _ = 2 * ‖B x‖ * ‖L‖ * ‖g‖ := by ring

/-- **The defect vanishes on the joining leaf** (where `Dv = 0` and `∇Ψ = a ∇s ≠ 0`). -/
theorem JoinSetting.defect_eq_zero_on_leaf
    (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ∀ x ∈ leaf V s t₀, currentDefect B Φ x = 0 := by
  intro x hx
  have hb := h.abs_defect_mul_le x hx.1
  rw [h.fderiv_departure_eq_zero x hx, norm_zero, mul_zero, zero_mul] at hb
  have hg : gradient Ψ x ≠ 0 := by
    rw [h.action.speed x hx.1, hx.2]
    exact smul_ne_zero h.speed_ne_zero (h.band.label.regular x hx.1)
  have hpos : 0 < ‖gradient Ψ x‖ ^ 2 := by positivity
  have := nonpos_of_mul_nonpos_left hb hpos
  exact abs_eq_zero.1 (le_antisymm (by linarith [this]) (abs_nonneg _))

/-- **Replacing the coefficients by a reference costs quadratic errors** (X155 §1: "Replacing
coefficients in the strain equations for `v` by a rotational reference determined by the
solution itself costs quadratic errors"). For any field `B_*` and scalar `ψ`,
`|(𝓛_v g)(B_*, w) + h dψ(w)| ≤ (2 |Dv| |B - B_*| + |h| |∇Ψ - ∇ψ|) |w|`. -/
theorem JoinSetting.strain_reference_error
    (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) {Bs : E3 → E3} {ψ : E3 → ℝ} :
    ∀ x ∈ V, ∀ w : E3,
      |inner ℝ (fderiv ℝ (K - rotationField o e) x (Bs x)) w +
          inner ℝ (Bs x) (fderiv ℝ (K - rotationField o e) x w) +
          currentDefect B Φ x * fderiv ℝ ψ x w| ≤
        (2 * ‖fderiv ℝ (K - rotationField o e) x‖ * ‖B x - Bs x‖ +
          |currentDefect B Φ x| * ‖gradient Ψ x - gradient ψ x‖) * ‖w‖ := by
  intro x hx w
  set L := fderiv ℝ (K - rotationField o e) x
  set c := currentDefect B Φ x
  have hs : inner ℝ (L (B x)) w + inner ℝ (B x) (L w) = -c * fderiv ℝ Ψ x w :=
    h.strain_eq x hx w
  have key : inner ℝ (L (Bs x)) w + inner ℝ (Bs x) (L w) + c * fderiv ℝ ψ x w =
      -(inner ℝ (L (B x - Bs x)) w + inner ℝ (B x - Bs x) (L w)) -
        c * inner ℝ (gradient Ψ x - gradient ψ x) w := by
    rw [fderiv_eq_inner_gradient] at hs ⊢
    rw [map_sub, inner_sub_left, inner_sub_left, inner_sub_left]
    linear_combination hs
  rw [key]
  have h1 : |inner ℝ (L (B x - Bs x)) w| ≤ ‖L‖ * ‖B x - Bs x‖ * ‖w‖ :=
    (abs_real_inner_le_norm _ _).trans
      (mul_le_mul_of_nonneg_right (L.le_opNorm _) (norm_nonneg _))
  have h2 : |inner ℝ (B x - Bs x) (L w)| ≤ ‖B x - Bs x‖ * (‖L‖ * ‖w‖) :=
    (abs_real_inner_le_norm _ _).trans
      (mul_le_mul_of_nonneg_left (L.le_opNorm _) (norm_nonneg _))
  have h3 : |c * inner ℝ (gradient Ψ x - gradient ψ x) w| ≤
      |c| * (‖gradient Ψ x - gradient ψ x‖ * ‖w‖) := by
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (abs_real_inner_le_norm _ _) (abs_nonneg _)
  calc |-(inner ℝ (L (B x - Bs x)) w + inner ℝ (B x - Bs x) (L w)) -
          c * inner ℝ (gradient Ψ x - gradient ψ x) w|
      ≤ |inner ℝ (L (B x - Bs x)) w| + |inner ℝ (B x - Bs x) (L w)| +
          |c * inner ℝ (gradient Ψ x - gradient ψ x) w| := by
        have a1 := abs_le.1 (le_refl |inner ℝ (L (B x - Bs x)) w|)
        have a2 := abs_le.1 (le_refl |inner ℝ (B x - Bs x) (L w)|)
        have a3 := abs_le.1 (le_refl |c * inner ℝ (gradient Ψ x - gradient ψ x) w|)
        rw [abs_le]
        constructor <;> linarith [a1.1, a1.2, a2.1, a2.2, a3.1, a3.2]
    _ ≤ ‖L‖ * ‖B x - Bs x‖ * ‖w‖ + ‖B x - Bs x‖ * (‖L‖ * ‖w‖) +
          |c| * (‖gradient Ψ x - gradient ψ x‖ * ‖w‖) := add_le_add (add_le_add h1 h2) h3
    _ = (2 * ‖L‖ * ‖B x - Bs x‖ + |c| * ‖gradient Ψ x - gradient ψ x‖) * ‖w‖ := by ring

/-- **Reconstruction of the field** (X155 §1: "`B = (K × ∇Ψ + A(Ψ) K)/|K|²`"):
`|K|² B = K × ∇Ψ + A K` on `V`. -/
theorem JoinSetting.field_reconstruction
    (h : JoinSetting V B p s I Φ K Ψ A a o e t₀) :
    ∀ x ∈ V, ‖K x‖ ^ 2 • B x = cross (K x) (gradient Ψ x) + A (s x) • K x := by
  intro x hx
  rw [h.action.primitive.gradient_eq x hx, cross_cross_eq, ← h.action.pairing x hx,
    angularPairing, real_inner_self_eq_norm_sq, real_inner_comm]
  abel


end Strain

end QS
