module

public import QS.Statements.IsodynamicJoinGeometry
import QS.Proofs.FamilyTranslation
import QS.Proofs.TranslationDefect
import QS.Proofs.PropagateFlat
import QS.Proofs.IsodynamicJoinGeometryCubic
import QS.Proofs.IsodynamicJoinGeometryLeaf
import QS.Proofs.IsodynamicJoinGeometryLocal
import QS.Lib.Vector3
import QS.Lib.FrenetCross
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Calculus.FDeriv.Comp
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.ContDiff.FTaylorSeries
import Mathlib.Analysis.Calculus.IteratedDeriv.Defs
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Topology.Order.Compact
import Mathlib.Topology.Algebra.Order.Field
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

/-! J1, `QS.IsodynamicJoinGeometry` (M280 `proofs/B4.5_J1.md`), lane M305.

Route (departures from B4.5_J1 in brackets):
* `B·Z = A(t₀)` and `B × Z = w(t₀) ∇s` on the join from B4.1a (`FamilyTranslation.proof`);
  `Z = R` to first order on the join from the match below (`PropagateFlat`); `[Z, B] = σB` with
  `σ = 0` on the join from B4.1d (`TranslationDefect.proof`), since `F` is constant there.
* `∇p = λ_p ∇s`, `∇F = λ_F ∇s` on the join with constants, by the label derivative along the joint
  family [no flow]. `P = (λ_p + λ_F/2)/w`.
* J1.1 [`x` is not constant on the join: at the top of the leaf `⟨r⊥, ∇s⟩ = 0`, while constant `x`
  forces `r⊥ ∥ ∇s`; no cylinder argument]. J1.2 [`g = ⟨y - o, B⟩` has `Bg = F₀` at its maximum on
  the leaf if `P = 0`; no integral curves]. J1.4 through the joint chart: `⟨B, e⟩ - P x / 2` has zero
  derivative along `B` and `R`, which span the tangent plane.
* J1.5, J1.7: `IsodynamicJoinGeometryCubic`.
* Open, as named lemmas: J1.3 (`pairing_ne_zero_on_join`, the area argument), J1.6.1
  (`turn_second_derivative`), J1.6.2–4 (`meridian_two_graphs`). -/

namespace QS.IsodynamicJoin

open Set Filter Topology
open scoped ContDiff

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {X : ℝ → ℝ × ℝ → E3} {M N : ℤ}
  {Φ : ℝ → E3 → E3} {Z : E3 → E3} {o e : E3} {t₀ : ℝ}

/-! ### Open steps -/

/-- J1.3 (B4.5_J1 §1): the pairing is nonzero on the join. The source argument integrates
`∇_T T = k N` around the meridian and uses the enclosed area. -/
theorem pairing_ne_zero_on_join (h : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hm : MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e) (hj : HasFluxStrengthJet B X t₀ 1) :
    ∀ y ∈ leaf V s t₀, angularPairing B Z y ≠ 0 := sorry

/-- J1.6.1 (B4.5_J1 §1): the second derivative of `ρ` along the meridian tangent at a turn. -/
theorem turn_second_derivative (h : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hm : MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e) (hj : HasFluxStrengthJet B X t₀ 1)
    (P A F₀ K : ℝ)
    (hH : ∀ y ∈ leaf V s t₀,
      gradient (fun a => p a + strengthSq B a / 2) y = P • cross (B y) (Z y))
    (hA : ∀ y ∈ leaf V s t₀, angularPairing B Z y = A)
    (hF : ∀ y ∈ leaf V s t₀, strengthSq B y = F₀)
    (hK : ∀ y ∈ leaf V s t₀,
      inner ℝ (cross (B y) (Z y)) (gradient (fun y => ‖rotationField o e y‖) y) =
        ‖rotationField o e y‖ * (K - P * ‖rotationField o e y‖ ^ 2 / 2)) :
    let R := rotationField o e
    let ρ := fun y => ‖R y‖
    let x := fun y => ρ y ^ 2
    let G := fun y => cross (B y) (Z y)
    let T := fun y => cross ((ρ y)⁻¹ • R y) (‖G y‖⁻¹ • G y)
    let Tρ := fun y => fderiv ℝ ρ y (T y)
    let c := fun r : ℝ => r * F₀ - A ^ 2 - r * (K - P * r / 2) ^ 2
    ∀ y ∈ leaf V s t₀, inner ℝ (G y) e = 0 →
      fderiv ℝ Tρ y (T y) = ρ y * deriv c (x y) / (x y * F₀ - A ^ 2) := sorry

/-- J1.6.2–4 (B4.5_J1 §1): the meridian is two graphs over `[a, b]` reflected in `z = z_c`. -/
theorem meridian_two_graphs (h : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hm : MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e) (hj : HasFluxStrengthJet B X t₀ 1)
    (a b : ℝ) (hab : (fun y => ‖rotationField o e y‖ ^ 2) '' leaf V s t₀ = Set.Icc a b) :
    ∃ (zc : ℝ) (hf : ℝ → ℝ), ContinuousOn hf (Set.Icc a b) ∧ hf a = 0 ∧ hf b = 0 ∧
      (∀ r ∈ Set.Ioo a b, 0 < hf r) ∧
      (fun y => (‖rotationField o e y‖ ^ 2, inner ℝ (y - o) e)) '' leaf V s t₀ =
        {q : ℝ × ℝ | q.1 ∈ Set.Icc a b ∧ (q.2 = zc + hf q.1 ∨ q.2 = zc - hf q.1)} := sorry

/-! ### Inputs from the setting -/

theorem fderiv_chart_eq_zero {X₀ : ℝ × ℝ → E3} {f : E3 → ℝ} {u : ℝ × ℝ}
    (hX : DifferentiableAt ℝ X₀ u) (hf : DifferentiableAt ℝ f (X₀ u))
    (hc : ∀ u', f (X₀ u') = f (X₀ u)) (v : ℝ × ℝ) : fderiv ℝ f (X₀ u) (fderiv ℝ X₀ u v) = 0 := by
  have h1 : fderiv ℝ (f ∘ X₀) u = (fderiv ℝ f (X₀ u)).comp (fderiv ℝ X₀ u) := fderiv_comp u hf hX
  have h2 : f ∘ X₀ = fun _ => f (X₀ u) := funext hc
  rw [h2, fderiv_const_apply] at h1
  have := congrArg (fun L => L v) h1
  simpa using this.symm

/-- `Z = R` and `DZ = DR` on the join, from the match on the leaves below. -/
theorem rot_eq_on_join (h : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hm : MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e) :
    ∀ y ∈ leaf V s t₀, Z y = rotationField o e y ∧
      fderiv ℝ Z y = fderiv ℝ (rotationField o e) y := by
  obtain ⟨ε, hε, hball⟩ := Metric.isOpen_iff.1 h.band.label.interval_open t₀ h.mem
  have hmatch : MatchesRotationOn V s (Ioo (t₀ - ε) t₀) Z o e := by
    intro t ht
    refine hm t ⟨hball ?_, ht.2⟩
    rw [Metric.mem_ball, Real.dist_eq, abs_lt]
    constructor <;> linarith [ht.1, ht.2]
  have hall := matchesRotationToAllOrders_of_below h.band.label.isOpen h.band.label.smooth
    h.band.label.regular h.translation.action.generator_smooth (by linarith : t₀ - ε < t₀) hmatch
  intro y hy
  have hZd : DifferentiableAt ℝ Z y :=
    diffAt_of_smooth h.band.label.isOpen h.translation.action.generator_smooth hy.1
  have hRd : DifferentiableAt ℝ (rotationField o e) y := (hasFDerivAt_rot o e y).differentiableAt
  constructor
  · have h0 := congrArg (fun L => L (fun _ => (0 : E3))) (hall y hy 0)
    simp only [iteratedFDeriv_zero_apply, Pi.sub_apply] at h0
    exact sub_eq_zero.1 (by simpa using h0)
  · ext1 ξ
    have h1 := congrArg (fun L => L (fun _ => ξ)) (hall y hy 1)
    simp only [iteratedFDeriv_one_apply] at h1
    rw [fderiv_sub hZd hRd] at h1
    simpa [sub_eq_zero] using h1

/-- The strength is constant on the join (order zero of the flux jet). -/
theorem strength_const (hj : HasFluxStrengthJet B X t₀ 1) (u u' : ℝ × ℝ) :
    strengthSq B (X t₀ u) = strengthSq B (X t₀ u') := by
  have := hj 0 (Nat.zero_le 1) u u'
  simpa [iteratedDeriv_zero] using this

/-- `[Z, B] = 0` on the join: B4.1d with `σ = Z log F = 0` there. -/
theorem bracket_on_join (h : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hj : HasFluxStrengthJet B X t₀ 1) :
    ∀ y ∈ leaf V s t₀, fderiv ℝ B y (Z y) = fderiv ℝ Z y (B y) := by
  intro y hy
  have hTD := ((TranslationDefect.proof V B p s I h.band X M N Φ Z h.translation).1 y hy.1).1
  have hX := h.translation.family.chart t₀ h.mem
  obtain ⟨u, rfl⟩ := chart_surj hX hy
  have hXd : DifferentiableAt ℝ (X t₀) u := hX.contDiff.differentiable (by simp) u
  have hV := h.band.label.isOpen
  have hBd : DifferentiableAt ℝ B (X t₀ u) := diffAt_of_smooth hV h.band.equilibrium.field_smooth hy.1
  have hFd : DifferentiableAt ℝ (strengthSq B) (X t₀ u) := by
    have : strengthSq B = fun y => ‖B y‖ ^ 2 := rfl
    rw [this]; exact (hBd.hasFDerivAt.norm_sq).differentiableAt
  have hFne : strengthSq B (X t₀ u) ≠ 0 := by
    have := h.band.equilibrium.nonzero _ hy.1
    simp only [strengthSq]; positivity
  have hlogd : DifferentiableAt ℝ (fun y => Real.log (strengthSq B y)) (X t₀ u) := hFd.log hFne
  have hZ := ((h.translation.orbit t₀ h.mem) u).1
  have hσ : translationSigma B Z (X t₀ u) = 0 := by
    rw [translationSigma, hZ]
    exact fderiv_chart_eq_zero hXd hlogd (fun u' => by rw [strength_const hj u' u]) _
  rw [hσ, zero_smul, VectorField.lieBracket, sub_eq_zero] at hTD
  exact hTD

/-! ### The top of the leaf, and `x` -/

theorem top_point (hV : IsOpen V) (hs : ContDiffOn ℝ ∞ s V) (hreg : ∀ x ∈ V, gradient s x ≠ 0)
    {X₀ : ℝ × ℝ → E3} (hX : IsJointChart (leaf V s t₀) B s X₀) (hcpt : IsCompact (leaf V s t₀))
    (he : ‖e‖ = 1) :
    ∃ y ∈ leaf V s t₀, inner ℝ (rperp o e y) (gradient s y) = 0 := by
  let z := fun y : E3 => inner ℝ e (y - o)
  have hz : ∀ y, HasFDerivAt z (innerSL ℝ e) y := by
    intro y
    have := (innerSL ℝ e).hasFDerivAt.comp y ((hasFDerivAt_id y).sub_const o)
    rw [ContinuousLinearMap.comp_id] at this
    exact this
  have hzc : Continuous z := by fun_prop
  obtain ⟨y, hy, hmax⟩ := hcpt.exists_isMaxOn ⟨X₀ 0, chart_mem hX 0⟩ hzc.continuousOn
  refine ⟨y, hy, ?_⟩
  have hperp : ∀ ξ, inner ℝ (gradient s y) ξ = 0 → inner ℝ e ξ = 0 := by
    intro ξ hξ
    have := lagrange hV hs hreg hX hy (hz y).differentiableAt (Or.inl fun y' hy' => hmax hy') hξ
    rwa [(hz y).fderiv, innerSL_apply_apply] at this
  have he' := eq_smul_of_perp (hreg y hy.1) hperp
  have hrp := inner_rperp_axis (o := o) he y
  have h3 := congrArg (fun v => inner ℝ (rperp o e y) v) he'
  rw [hrp, inner_smul_right] at h3
  have hc : inner ℝ e (gradient s y) / ‖gradient s y‖ ^ 2 ≠ 0 := by
    intro h0
    rw [h0, zero_smul] at he'
    have : ‖e‖ = 0 := by rw [he']; simp
    rw [he] at this; exact one_ne_zero this
  exact (mul_eq_zero.1 h3.symm).resolve_left hc

theorem x_not_const (hV : IsOpen V) (hs : ContDiffOn ℝ ∞ s V) (hreg : ∀ x ∈ V, gradient s x ≠ 0)
    {X₀ : ℝ × ℝ → E3} (hX : IsJointChart (leaf V s t₀) B s X₀) (hcpt : IsCompact (leaf V s t₀))
    (he : ‖e‖ = 1) (hR : ∀ y ∈ leaf V s t₀, rotationField o e y ≠ 0) (c : ℝ) :
    ¬ ∀ y ∈ leaf V s t₀, ‖rotationField o e y‖ ^ 2 = c := by
  intro hc
  obtain ⟨y, hy, htop⟩ := top_point (o := o) hV hs hreg hX hcpt he
  have hperp : ∀ ξ, inner ℝ (gradient s y) ξ = 0 → inner ℝ (rperp o e y) ξ = 0 := by
    intro ξ hξ
    have := lagrange_const hV hs hreg hX hy (differentiableAt_x o e y)
      (fun y' hy' => by
        show ‖rotationField o e y'‖ ^ 2 = ‖rotationField o e y‖ ^ 2
        rw [hc y' hy', hc y hy]) hξ
    rw [fderiv_x_apply he] at this
    linarith
  have h1 := eq_smul_of_perp (hreg y hy.1) hperp
  have h3 : inner ℝ (rperp o e y) (rperp o e y) = 0 := by
    have := congrArg (fun v => inner ℝ v (rperp o e y)) h1
    rw [this, inner_smul_left, real_inner_comm (rperp o e y) (gradient s y), htop]; simp
  rw [inner_rperp_self he] at h3
  exact hR y hy (norm_eq_zero.1 (pow_eq_zero_iff (n := 2) (by norm_num) |>.1 h3))

/-- At an extremum of `x` on the leaf, `∇s ⊥ e` (a turn). -/
theorem turn_of_extr (hV : IsOpen V) (hs : ContDiffOn ℝ ∞ s V) (hreg : ∀ x ∈ V, gradient s x ≠ 0)
    {X₀ : ℝ × ℝ → E3} (hX : IsJointChart (leaf V s t₀) B s X₀) (he : ‖e‖ = 1) {y : E3}
    (hy : y ∈ leaf V s t₀) (hR : rotationField o e y ≠ 0)
    (hext : (∀ y' ∈ leaf V s t₀, ‖rotationField o e y'‖ ^ 2 ≤ ‖rotationField o e y‖ ^ 2) ∨
      (∀ y' ∈ leaf V s t₀, ‖rotationField o e y‖ ^ 2 ≤ ‖rotationField o e y'‖ ^ 2)) :
    inner ℝ (gradient s y) e = 0 := by
  have hperp : ∀ ξ, inner ℝ (gradient s y) ξ = 0 → inner ℝ (rperp o e y) ξ = 0 := by
    intro ξ hξ
    have := lagrange hV hs hreg hX hy (differentiableAt_x o e y) hext hξ
    rw [fderiv_x_apply he] at this
    linarith
  have h1 := eq_smul_of_perp (hreg y hy.1) hperp
  have h2 := inner_rperp_axis (o := o) he y
  rw [h1, inner_smul_left] at h2
  have hc : inner ℝ (rperp o e y) (gradient s y) / ‖gradient s y‖ ^ 2 ≠ 0 := by
    intro h0
    rw [h0, zero_smul] at h1
    have h3 := inner_rperp_self (o := o) he y
    rw [h1, inner_zero_left] at h3
    exact hR (norm_eq_zero.1 (pow_eq_zero_iff (n := 2) (by norm_num) |>.1 h3.symm))
  simp only [conj_trivial] at h2
  exact (mul_eq_zero.1 h2).resolve_left hc

/-! ### J1.4, the first integral -/

/-- `⟨e, B⟩ - (P/2)|R|²` is constant on the join: its derivative vanishes along `B` (force
balance) and along `R` (`[Z, B] = 0`, `DZ = DR`), and these span `∇s^⊥` since `B × R = w∇s ≠ 0`. -/
theorem first_integral (hV : IsOpen V) (hs : ContDiffOn ℝ ∞ s V)
    (hreg : ∀ x ∈ V, gradient s x ≠ 0) {X₀ : ℝ × ℝ → E3} (hX : IsJointChart (leaf V s t₀) B s X₀)
    (he : ‖e‖ = 1) (hB : ContDiffOn ℝ ∞ B V) (hp : ContDiffOn ℝ ∞ p V)
    (hbal : ∀ x ∈ V, cross (curl B x) (B x) = gradient p x) (P w : ℝ) (hw : w ≠ 0)
    (hZR : ∀ y ∈ leaf V s t₀, Z y = rotationField o e y ∧
      fderiv ℝ Z y = fderiv ℝ (rotationField o e) y)
    (hbr : ∀ y ∈ leaf V s t₀, fderiv ℝ B y (Z y) = fderiv ℝ Z y (B y))
    (hG : ∀ y ∈ leaf V s t₀, cross (B y) (Z y) = w • gradient s y)
    (hH : ∀ y ∈ leaf V s t₀,
      gradient (fun a => p a + strengthSq B a / 2) y = P • cross (B y) (Z y)) :
    ∀ y ∈ leaf V s t₀, ∀ y' ∈ leaf V s t₀,
      inner ℝ e (B y) - P / 2 * ‖rotationField o e y‖ ^ 2 =
        inner ℝ e (B y') - P / 2 * ‖rotationField o e y'‖ ^ 2 := by
  -- the derivative
  have hf : ∀ y ∈ V, HasFDerivAt (fun y => inner ℝ e (B y) - P / 2 * ‖rotationField o e y‖ ^ 2)
      ((innerSL ℝ e).comp (fderiv ℝ B y) -
        (P / 2) • (2 • (innerSL ℝ (rotationField o e y)).comp (crossLeftCLM e))) y := by
    intro y hy
    have h1 := (innerSL ℝ e).hasFDerivAt.comp y (diffAt_of_smooth hV hB hy).hasFDerivAt
    have h2 := (hasFDerivAt_x o e y).const_mul (P / 2)
    exact h1.sub h2
  have hD : ∀ y ∈ V, ∀ ξ, fderiv ℝ (fun y => inner ℝ e (B y) - P / 2 * ‖rotationField o e y‖ ^ 2)
      y ξ = inner ℝ e (fderiv ℝ B y ξ) - P * inner ℝ (rperp o e y) ξ := by
    intro y hy ξ
    have hx' : (2 • (innerSL ℝ (rotationField o e y)).comp (crossLeftCLM e)) ξ =
        2 * inner ℝ (rperp o e y) ξ := by
      rw [← (hasFDerivAt_x o e y).fderiv]; exact fderiv_x_apply he y ξ
    rw [(hf y hy).fderiv, ContinuousLinearMap.sub_apply, ContinuousLinearMap.smul_apply, hx']
    simp only [ContinuousLinearMap.comp_apply, innerSL_apply_apply, smul_eq_mul]
    ring
  -- tangent directions
  have htan : ∀ y ∈ leaf V s t₀, ∀ ξ, inner ℝ (gradient s y) ξ = 0 →
      fderiv ℝ (fun y => inner ℝ e (B y) - P / 2 * ‖rotationField o e y‖ ^ 2) y ξ = 0 := by
    intro y hy ξ hξ
    set D := fderiv ℝ (fun y => inner ℝ e (B y) - P / 2 * ‖rotationField o e y‖ ^ 2) y with hDdef
    have hRy : rotationField o e y = cross e (y - o) := rfl
    have hBdB : D (B y) = 0 := by
      rw [hD y hy.1]
      have h1 : inner ℝ e (fderiv ℝ B y (B y)) =
          P * inner ℝ (cross (B y) (rotationField o e y)) e := by
        rw [real_inner_comm, accel_eq hV hB hp hbal hy.1, fderiv_eq_inner_gradient, hH y hy,
          (hZR y hy).1, inner_smul_left]
        simp
      rw [h1, hRy, inner_cross_rot_axis he, inner_rperp_eq, real_inner_comm (B y) (y - o),
        real_inner_comm (B y) e]
      ring
    have hBdR : D (rotationField o e y) = 0 := by
      rw [hD y hy.1, ← (hZR y hy).1, hbr y hy, (hZR y hy).2, fderiv_rot_apply, (hZR y hy).1,
        inner_rperp_rot, real_inner_comm]
      simp [inner_cross_self_left]
    have hN : cross (B y) (rotationField o e y) = w • gradient s y := by
      rw [← (hZR y hy).1]; exact hG y hy
    have hNξ : inner ℝ ξ (cross (B y) (rotationField o e y)) = 0 := by
      rw [hN, inner_smul_right, real_inner_comm, hξ, mul_zero]
    have hNne : ‖cross (B y) (rotationField o e y)‖ ^ 2 ≠ 0 := by
      rw [hN, norm_smul, mul_pow]
      exact mul_ne_zero (by positivity) (by have := hreg y hy.1; positivity)
    have hspan := span_identity (B y) (rotationField o e y) ξ
    rw [hNξ, zero_smul, add_zero] at hspan
    have := congrArg D hspan
    rw [map_smul, map_add, map_smul, map_smul, hBdB, hBdR, smul_zero, smul_zero, add_zero,
      smul_eq_mul] at this
    exact (mul_eq_zero.1 this).resolve_left hNne
  -- constancy through the chart
  have hXd : ∀ u, DifferentiableAt ℝ X₀ u := fun u => hX.contDiff.differentiable (by simp) u
  have hdiff : Differentiable ℝ
      ((fun y => inner ℝ e (B y) - P / 2 * ‖rotationField o e y‖ ^ 2) ∘ X₀) := fun u =>
    (hf _ (chart_mem hX u).1).differentiableAt.comp u (hXd u)
  have hzero : ∀ u, fderiv ℝ
      ((fun y => inner ℝ e (B y) - P / 2 * ‖rotationField o e y‖ ^ 2) ∘ X₀) u = 0 := by
    intro u
    rw [fderiv_comp u (hf _ (chart_mem hX u).1).differentiableAt (hXd u)]
    refine ContinuousLinearMap.ext fun v => ?_
    simp only [ContinuousLinearMap.comp_apply, ContinuousLinearMap.zero_apply]
    apply htan _ (chart_mem hX u)
    rw [← fderiv_eq_inner_gradient]
    exact fderiv_chart_eq_zero (hXd u) (diffAt_of_smooth hV hs (chart_mem hX u).1)
      (fun u' => by rw [(chart_mem hX u').2, (chart_mem hX u).2]) v
  intro y hy y' hy'
  obtain ⟨u, rfl⟩ := chart_surj hX hy
  obtain ⟨u', rfl⟩ := chart_surj hX hy'
  exact is_const_of_fderiv_eq_zero hdiff hzero u u'

end QS.IsodynamicJoin
