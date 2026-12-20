module

public import QS.Defs.FamilyTranslation
public import QS.Proofs.IsodynamicJoinShearAlgebra
public import QS.Proofs.IsodynamicJoinGeometryLocal
public import QS.Proofs.IsodynamicJoinShearFlux
import QS.Proofs.FamilyTranslation
import QS.Proofs.IsodynamicJoinGeometry
import QS.Proofs.ZeroMomentBracketCross
import QS.Lib.Vector3
import Mathlib.Analysis.Calculus.FDeriv.Symmetric
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Pow
import Mathlib.Analysis.Calculus.FDeriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Basic
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.IteratedDeriv.Defs
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

/-! The profile equations (B) of J2 at the join (M286 `J2_leanready.md` §3, B.1–B.3), lane M322.

Notation at a point `y` of the join `S₀`: `G = B × Z` (`= w ∇s`, and `∇Ψ` in M286), `r⊥ = rperp`,
`x = |R|²`, `U = K - P x / 2`, `f = ⟨G, r⊥⟩` (`= ρ Ψ_ρ`). The jets are `Φ₁ = λ_F / w` and
`A₁ = λ_A / w`, with `∇F = λ_F ∇s` and `∇⟨B, Z⟩ = λ_A ∇s` on `S₀`.

* `first_integral_jet` (M286 L0 and Step A, A.1–A.6): the first integral to first order,
  `f = x (K + K₁ Ψ - (P + P₁ Ψ) x / 2)` up to a zero 1-jet on `S₀` (`DΨ = G` there). L0 is proved
  (`IsodynamicJoinShearFlux`). Step A: A.3 and A.6 are proved (`first_integral_jet_of_flat`);
  A.1–A.5 (`Xκ` is one constant on the join) is the **open** named lemma `kappa_normal_const`.
* `profile_pointwise` (B.1–B.2, proved): Lagrange's identity `|Z|² F = ⟨B, Z⟩² + |G|²`,
  differentiated along `r⊥`; `⟨G, DG r⊥⟩ = ⟨DG G, r⊥⟩` (`G = w(s) ∇s`, a symmetric Hessian);
  `first_integral_jet` along `G`. Divided by `x`, this is `𝓑(x) = 0`.
* `profile_rows_geom` (B.3, proved): `𝓑` vanishes on `x(S₀) = [a, b]`, so all three rows hold. -/

public section

namespace QS.JoinShear

open Set Filter Topology QS.IsodynamicJoin
open scoped ContDiff

/-- Lagrange's identity for the cross product. -/
theorem norm_sq_mul_norm_sq_eq (u v : E3) :
    ‖u‖ ^ 2 * ‖v‖ ^ 2 = inner ℝ u v ^ 2 + ‖cross u v‖ ^ 2 := by
  simp only [norm_sq_eq_sum3, inner_eq_sum3, cross_apply_zero, cross_apply_one, cross_apply_two]
  ring

theorem hasFDerivAt_rperp (o e y : E3) :
    HasFDerivAt (rperp o e)
      (ContinuousLinearMap.id ℝ E3 - (innerSL ℝ e).smulRight e) y := by
  have h1 : HasFDerivAt (fun y : E3 => y - o) (ContinuousLinearMap.id ℝ E3) y :=
    (hasFDerivAt_id y).sub_const o
  have h2 : HasFDerivAt (fun y : E3 => inner ℝ e (y - o) • e) ((innerSL ℝ e).smulRight e) y := by
    have h3 : HasFDerivAt (fun y : E3 => innerSL ℝ e (y - o)) ((innerSL ℝ e).comp
        (ContinuousLinearMap.id ℝ E3)) y := (innerSL ℝ e).hasFDerivAt.comp y h1
    have h4 := h3.smul_const e
    simpa using h4
  have h5 := h1.sub h2
  have hfun : rperp o e = fun y => (y - o) - inner ℝ e (y - o) • e := by
    funext y; rw [rperp, real_inner_comm]
  rw [hfun]
  exact h5

theorem fderiv_rperp_apply (o e y ξ : E3) :
    fderiv ℝ (rperp o e) y ξ = ξ - inner ℝ ξ e • e := by
  rw [(hasFDerivAt_rperp o e y).fderiv]
  simp [real_inner_comm]

/-- `D(W(s) ∇s)` is symmetric for a `C²` label `s` (its Hessian is symmetric). -/
theorem inner_fderiv_smul_gradient_comm {W : ℝ → ℝ} {s : E3 → ℝ} {y : E3}
    (hW : DifferentiableAt ℝ W (s y)) (hs : ContDiffAt ℝ 2 s y) (u v : E3) :
    inner ℝ (fderiv ℝ (fun y => W (s y) • gradient s y) y u) v =
      inner ℝ (fderiv ℝ (fun y => W (s y) • gradient s y) y v) u := by
  have hD : ContDiffAt ℝ 1 (fderiv ℝ s) y := hs.fderiv_right (by norm_num)
  have hdD : DifferentiableAt ℝ (fderiv ℝ s) y := hD.differentiableAt (by norm_num)
  have hsd : DifferentiableAt ℝ s y := hs.differentiableAt (by norm_num)
  have hsymm := hs.isSymmSndFDerivAt (by simp [minSmoothness_of_isRCLikeNormedField])
  let T : (E3 →L[ℝ] ℝ) →L[ℝ] E3 :=
    (InnerProductSpace.toDual ℝ E3).symm.toContinuousLinearEquiv.toContinuousLinearMap
  have hg : gradient s = fun y => T (fderiv ℝ s y) := rfl
  have hgr : HasFDerivAt (gradient s) (T.comp (fderiv ℝ (fderiv ℝ s) y)) y := by
    rw [hg]; exact T.hasFDerivAt.comp y hdD.hasFDerivAt
  have hWs : HasFDerivAt (fun y => W (s y)) ((fderiv ℝ W (s y)).comp (fderiv ℝ s y)) y :=
    hW.hasFDerivAt.comp y hsd.hasFDerivAt
  have hprod : HasFDerivAt (fun y => W (s y) • gradient s y)
      (W (s y) • T.comp (fderiv ℝ (fderiv ℝ s) y) +
        ((fderiv ℝ W (s y)).comp (fderiv ℝ s y)).smulRight (gradient s y)) y := hWs.smul hgr
  have hT : ∀ (φ : E3 →L[ℝ] ℝ) (v : E3), inner ℝ (T φ) v = φ v := fun φ v => by
    simp [T, InnerProductSpace.toDual_symm_apply]
  have hL : ∀ c : ℝ, fderiv ℝ W (s y) c = c * fderiv ℝ W (s y) 1 := fun c => by
    rw [← smul_eq_mul, ← (fderiv ℝ W (s y)).map_smul, smul_eq_mul, mul_one]
  rw [hprod.fderiv]
  simp only [ContinuousLinearMap.add_apply, ContinuousLinearMap.smul_apply,
    ContinuousLinearMap.comp_apply, ContinuousLinearMap.smulRight_apply, inner_add_left,
    real_inner_smul_left, hT]
  rw [hsymm u v, hL (fderiv ℝ s y u), hL (fderiv ℝ s y v), fderiv_eq_inner_gradient s y u,
    fderiv_eq_inner_gradient s y v]
  ring

/-- The profile polynomial `𝓑(r) = q₀ + q₁ r + q₂ r²` of M286 §3 B.2, with `a₀ = A²`, `a₁ = 2AA₁`. -/
noncomputable def profilePoly (F₀ Φ₁ K P A K₁ P₁ A₁ r : ℝ) : ℝ :=
  2 * (K - P * r / 2) * (K - 3 / 2 * P * r) + 2 * (K₁ - P₁ * r / 2) * (r * F₀ - A ^ 2) -
    2 * F₀ - (r * Φ₁ - 2 * A * A₁) * (K - P * r / 2)

/-- `κ = f / x + Q(s) x / 2`: M286 §2's `κ = Ψ_ρ/ρ + P(Ψ) x/2`, with `f = ⟨B × Z, r⊥⟩ = ρ Ψ_ρ`
(`B × Z = ∇Ψ` on `V`) and the force profile `P(Ψ) = Q(s)` written in the label. -/
noncomputable def kappa (B Z : E3 → E3) (s : E3 → ℝ) (o e : E3) (Q : ℝ → ℝ) (y : E3) : ℝ :=
  inner ℝ (cross (B y) (Z y)) (rperp o e y) / ‖rotationField o e y‖ ^ 2 +
    Q (s y) * ‖rotationField o e y‖ ^ 2 / 2

/-- `⟨G, r⊥⟩ = ρ ⟨G, ∇ρ⟩`, so J1's `⟨G, ∇ρ⟩ = ρ U` gives `f = x U`. -/
theorem inner_rperp_eq_of_rho {o e : E3} (he : ‖e‖ = 1) {y G : E3} {K P : ℝ}
    (hρ : 0 < ‖rotationField o e y‖)
    (hK : inner ℝ G (gradient (fun y => ‖rotationField o e y‖) y) =
      ‖rotationField o e y‖ * (K - P * ‖rotationField o e y‖ ^ 2 / 2)) :
    inner ℝ G (rperp o e y) =
      ‖rotationField o e y‖ ^ 2 * (K - P * ‖rotationField o e y‖ ^ 2 / 2) := by
  have hRne : rotationField o e y ≠ 0 := norm_pos_iff.1 hρ
  have h1 : inner ℝ (rperp o e y) G / ‖rotationField o e y‖ =
      ‖rotationField o e y‖ * (K - P * ‖rotationField o e y‖ ^ 2 / 2) := by
    rw [← fderiv_rho_apply he hRne, fderiv_eq_inner_gradient, real_inner_comm]; exact hK
  rw [div_eq_iff hρ.ne'] at h1
  rw [real_inner_comm, h1]; ring

/-- **Step A, A.1–A.5** (M286 §2), given L0 (`hflat`): **open**. There is a force profile `Q`
(M286's `P(Ψ) = p'(Ψ) + Φ'(Ψ)/2` in the label, so `Q(t₀) = P`) such that `Xκ = ⟨∇κ, ∇Ψ⟩ / |∇Ψ|²`
is one constant `K₁` on the join (A.5), with `∇Ψ = B × Z`. The source's route: the vertical force
balance `Bκ = -∂_z r / 2` on the known side (A.1), so `Bκ = 0` and `D(Bκ) = 0` on the join by L0
(A.2); then `B(Xκ) = X(Bκ) - μ Bκ` from `[X, B] Ψ = 0` (A.4) and `R(Xκ) = 0` (rotation invariance
on the known side), so `Xκ` is constant along the join (A.5). -/
theorem kappa_normal_const (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3) (t₀ : ℝ)
    (hset : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hknown : MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e)
    (hjet : HasFluxStrengthJet B X t₀ 2)
    (hflat : ∀ y ∈ leaf V s t₀, fderiv ℝ (fluxRemainder B s X t₀) y = 0 ∧
      fderiv ℝ (fderiv ℝ (fluxRemainder B s X t₀)) y = 0)
    (w P A F₀ K : ℝ) (hw : w ≠ 0) (hP : P ≠ 0) (hA : A ≠ 0) (hF₀ : 0 < F₀)
    (hS : ∀ y ∈ leaf V s t₀, 0 < ‖rotationField o e y‖ ∧
      cross (B y) (Z y) = w • gradient s y ∧
      gradient (fun a => p a + strengthSq B a / 2) y = P • cross (B y) (Z y) ∧
      angularPairing B Z y = A ∧ strengthSq B y = F₀ ∧
      inner ℝ (cross (B y) (Z y)) (gradient (fun y => ‖rotationField o e y‖) y) =
        ‖rotationField o e y‖ * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ∧
      inner ℝ (cross (B y) (Z y)) e ^ 2 =
        ‖rotationField o e y‖ ^ 2 * F₀ - A ^ 2 -
          ‖rotationField o e y‖ ^ 2 * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ^ 2) :
    ∃ Q : ℝ → ℝ, Q t₀ = P ∧ DifferentiableAt ℝ Q t₀ ∧ ∃ K₁ : ℝ, ∀ y ∈ leaf V s t₀,
      inner ℝ (gradient (kappa B Z s o e Q) y) (cross (B y) (Z y)) =
        K₁ * ‖cross (B y) (Z y)‖ ^ 2 := sorry

/-- **Step A, A.3 and A.6** (M286 §2), from A.1–A.5 (`kappa_normal_const`): the first integral to
first order on the join. With `f = ⟨G, r⊥⟩ = ρ Ψ_ρ`, `DΨ = G` and `Ψ = 0` on `S₀`, M286 A.6 (`Ξ` has
zero 1-jet) says `Df = D[x (K - P x / 2)] + x (K₁ - P₁ x / 2) ⟨G, ·⟩` on `S₀`, with `K₁ = Xκ` and
`P₁ = Q'(t₀) / w` (`= p''(0) + Φ₂/2`). A.3: `κ = K` on the join, from J1's `⟨G, ∇ρ⟩ = ρ U`; so
`∇κ = K₁ w ∇s` there. A.6: differentiate `x κ = f + Q(s) x² / 2`. -/
theorem first_integral_jet_of_flat (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3) (t₀ : ℝ)
    (hset : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hknown : MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e)
    (hjet : HasFluxStrengthJet B X t₀ 2)
    (hflat : ∀ y ∈ leaf V s t₀, fderiv ℝ (fluxRemainder B s X t₀) y = 0 ∧
      fderiv ℝ (fderiv ℝ (fluxRemainder B s X t₀)) y = 0)
    (w P A F₀ K : ℝ) (hw : w ≠ 0) (hP : P ≠ 0) (hA : A ≠ 0) (hF₀ : 0 < F₀)
    (hS : ∀ y ∈ leaf V s t₀, 0 < ‖rotationField o e y‖ ∧
      cross (B y) (Z y) = w • gradient s y ∧
      gradient (fun a => p a + strengthSq B a / 2) y = P • cross (B y) (Z y) ∧
      angularPairing B Z y = A ∧ strengthSq B y = F₀ ∧
      inner ℝ (cross (B y) (Z y)) (gradient (fun y => ‖rotationField o e y‖) y) =
        ‖rotationField o e y‖ * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ∧
      inner ℝ (cross (B y) (Z y)) e ^ 2 =
        ‖rotationField o e y‖ ^ 2 * F₀ - A ^ 2 -
          ‖rotationField o e y‖ ^ 2 * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ^ 2) :
    ∃ K₁ P₁ : ℝ, ∀ y ∈ leaf V s t₀, ∀ ξ : E3,
      fderiv ℝ (fun y => inner ℝ (cross (B y) (Z y)) (rperp o e y)) y ξ =
        fderiv ℝ (fun y => ‖rotationField o e y‖ ^ 2 *
          (K - P * ‖rotationField o e y‖ ^ 2 / 2)) y ξ +
        ‖rotationField o e y‖ ^ 2 * (K₁ - P₁ * ‖rotationField o e y‖ ^ 2 / 2) *
          inner ℝ (cross (B y) (Z y)) ξ := by
  obtain ⟨Q, hQ0, hQd, K₁, hK₁⟩ := kappa_normal_const V B p s I X M N Φ Z o e t₀ hset hknown
    hjet hflat w P A F₀ K hw hP hA hF₀ hS
  refine ⟨K₁, deriv Q t₀ / w, fun y hy ξ => ?_⟩
  have hV : IsOpen V := hset.band.label.isOpen
  have hs : ContDiffOn ℝ ∞ s V := hset.band.label.smooth
  have hreg : ∀ x ∈ V, gradient s x ≠ 0 := hset.band.label.regular
  have he : ‖e‖ = 1 := hset.unit
  have hB : ContDiffOn ℝ ∞ B V := hset.band.equilibrium.field_smooth
  have hZs : ContDiffOn ℝ ∞ Z V := hset.translation.action.generator_smooth
  have hX := hset.translation.family.chart t₀ hset.mem
  set κ := kappa B Z s o e Q with hκdef
  -- A.3: `κ = K` on the join
  have hκK : ∀ y' ∈ leaf V s t₀, κ y' = K := by
    intro y' hy'
    obtain ⟨hρ', -, -, -, -, hK', -⟩ := hS y' hy'
    have hx' : ‖rotationField o e y'‖ ^ 2 ≠ 0 := by positivity
    simp only [hκdef, kappa, hy'.2, hQ0, inner_rperp_eq_of_rho he hρ' hK']
    field_simp
    ring
  obtain ⟨hρ, hG, -, -, -, -, -⟩ := hS y hy
  have hx0 : ‖rotationField o e y‖ ^ 2 ≠ 0 := by positivity
  have hfd : DifferentiableAt ℝ (fun y => inner ℝ (cross (B y) (Z y)) (rperp o e y)) y :=
    (ZeroMoment.differentiableAt_cross (diffAt_of_smooth hV hB hy.1)
      (diffAt_of_smooth hV hZs hy.1)).inner ℝ (hasFDerivAt_rperp o e y).differentiableAt
  have hsd : DifferentiableAt ℝ s y := diffAt_of_smooth hV hs hy.1
  have hQd' : HasDerivAt Q (deriv Q t₀) (s y) := by rw [hy.2]; exact hQd.hasDerivAt
  have hQs : HasFDerivAt (fun y => Q (s y)) (deriv Q t₀ • fderiv ℝ s y) y :=
    hQd'.comp_hasFDerivAt y hsd.hasFDerivAt
  have hxd : HasFDerivAt (fun y => ‖rotationField o e y‖ ^ 2)
      (fderiv ℝ (fun y => ‖rotationField o e y‖ ^ 2) y) y :=
    (differentiableAt_x o e y).hasFDerivAt
  have hκd : DifferentiableAt ℝ κ y := by
    have h1 : DifferentiableAt ℝ (fun y => inner ℝ (cross (B y) (Z y)) (rperp o e y) *
        (‖rotationField o e y‖ ^ 2)⁻¹) y :=
      hfd.mul ((differentiableAt_x o e y).fun_inv hx0)
    have h2 : DifferentiableAt ℝ (fun y => Q (s y) * ‖rotationField o e y‖ ^ 2 * (2 : ℝ)⁻¹) y :=
      (hQs.differentiableAt.mul (differentiableAt_x o e y)).mul_const _
    have hκe : κ = fun y => inner ℝ (cross (B y) (Z y)) (rperp o e y) *
        (‖rotationField o e y‖ ^ 2)⁻¹ + Q (s y) * ‖rotationField o e y‖ ^ 2 * (2 : ℝ)⁻¹ := by
      funext y; simp only [hκdef, kappa, div_eq_mul_inv]
    rw [hκe]; exact h1.add h2
  -- `∇κ = K₁ w ∇s` at `y`
  have hgκ := gradient_eq_smul_of_const hV hs hreg hX hy hκd
    (fun y' hy' => by rw [hκK y' hy', hκK y hy])
  have hgs : ‖gradient s y‖ ^ 2 ≠ 0 := by have := hreg y hy.1; positivity
  have hcoef : inner ℝ (gradient κ y) (gradient s y) / ‖gradient s y‖ ^ 2 = K₁ * w := by
    have h := hK₁ y hy
    rw [hG, real_inner_smul_right, norm_smul, mul_pow, Real.norm_eq_abs, sq_abs] at h
    rw [div_eq_iff hgs]
    apply mul_left_cancel₀ hw
    linear_combination h
  have hκξ : fderiv ℝ κ y ξ = K₁ * w * fderiv ℝ s y ξ := by
    rw [fderiv_eq_inner_gradient, hgκ, hcoef, real_inner_smul_left, fderiv_eq_inner_gradient]
  -- A.6: `x κ = f + Q(s) x² / 2` near `y`, differentiated
  have hev : (fun y' => ‖rotationField o e y'‖ ^ 2 * κ y') =ᶠ[𝓝 y]
      fun y' => inner ℝ (cross (B y') (Z y')) (rperp o e y') +
        (1 / 2 : ℝ) * (Q (s y') * (‖rotationField o e y'‖ ^ 2 * ‖rotationField o e y'‖ ^ 2)) := by
    have key : ∀ a b c : ℝ, b ≠ 0 → b * (a / b + c * b / 2) = a + 1 / 2 * (c * (b * b)) := by
      intro a b c hb; field_simp
    filter_upwards [(differentiableAt_x o e y).continuousAt.eventually_ne hx0] with y' hy'
    exact key _ _ _ hy'
  have hL : HasFDerivAt (fun y' => ‖rotationField o e y'‖ ^ 2 * κ y')
      (‖rotationField o e y‖ ^ 2 • fderiv ℝ κ y +
        κ y • fderiv ℝ (fun y => ‖rotationField o e y‖ ^ 2) y) y :=
    hxd.mul hκd.hasFDerivAt
  have hR := (hfd.hasFDerivAt.add ((hQs.mul (hxd.mul hxd)).const_mul (1 / 2 : ℝ)))
  have e1 := congrArg (fun L : E3 →L[ℝ] ℝ => L ξ) (hL.unique (hR.congr_of_eventuallyEq hev))
  simp only [ContinuousLinearMap.add_apply, ContinuousLinearMap.smul_apply, smul_eq_mul,
    Pi.mul_apply] at e1
  rw [hκK y hy, hκξ, hy.2, hQ0] at e1
  have hU : HasFDerivAt (fun y => ‖rotationField o e y‖ ^ 2 *
      (K - P * ‖rotationField o e y‖ ^ 2 / 2))
      (K • fderiv ℝ (fun y => ‖rotationField o e y‖ ^ 2) y -
        (P / 2) • (‖rotationField o e y‖ ^ 2 • fderiv ℝ (fun y => ‖rotationField o e y‖ ^ 2) y +
          ‖rotationField o e y‖ ^ 2 • fderiv ℝ (fun y => ‖rotationField o e y‖ ^ 2) y)) y :=
    ((hxd.mul_const K).sub ((hxd.mul hxd).const_mul (P / 2))).congr_of_eventuallyEq
      (Filter.Eventually.of_forall fun y' => by simp only [Pi.mul_apply, Pi.sub_apply]; ring)
  rw [hU.fderiv, hG, real_inner_smul_left, ← fderiv_eq_inner_gradient]
  simp only [ContinuousLinearMap.sub_apply, ContinuousLinearMap.add_apply,
    ContinuousLinearMap.smul_apply, smul_eq_mul]
  have hw2 : deriv Q t₀ / w * w = deriv Q t₀ := div_mul_cancel₀ _ hw
  linear_combination (-1 : ℝ) * e1 +
    ‖rotationField o e y‖ ^ 2 * ‖rotationField o e y‖ ^ 2 * fderiv ℝ s y ξ / 2 * hw2

/-- **L0 and Step A** (M286 §§1–2, A.1–A.6): the first integral to first order on the join.
With `f = ⟨G, r⊥⟩ = ρ Ψ_ρ`, `DΨ = G` and `Ψ = 0` on `S₀`, M286 A.6 (`Ξ` has zero 1-jet) says
`Df = D[x (K - P x / 2)] + x (K₁ - P₁ x / 2) ⟨G, ·⟩` on `S₀`, with constants `K₁ = Xκ` and
`P₁ = p''(0) + Φ₂/2`. L0 is proved (`IsodynamicJoinShearFlux`); Step A is `first_integral_jet_of_flat`
(open part: `kappa_normal_const`). -/
theorem first_integral_jet (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3) (t₀ : ℝ)
    (hset : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hknown : MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e)
    (hjet : HasFluxStrengthJet B X t₀ 2)
    (w P A F₀ K : ℝ) (hw : w ≠ 0) (hP : P ≠ 0) (hA : A ≠ 0) (hF₀ : 0 < F₀)
    (hS : ∀ y ∈ leaf V s t₀, 0 < ‖rotationField o e y‖ ∧
      cross (B y) (Z y) = w • gradient s y ∧
      gradient (fun a => p a + strengthSq B a / 2) y = P • cross (B y) (Z y) ∧
      angularPairing B Z y = A ∧ strengthSq B y = F₀ ∧
      inner ℝ (cross (B y) (Z y)) (gradient (fun y => ‖rotationField o e y‖) y) =
        ‖rotationField o e y‖ * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ∧
      inner ℝ (cross (B y) (Z y)) e ^ 2 =
        ‖rotationField o e y‖ ^ 2 * F₀ - A ^ 2 -
          ‖rotationField o e y‖ ^ 2 * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ^ 2) :
    ∃ K₁ P₁ : ℝ, ∀ y ∈ leaf V s t₀, ∀ ξ : E3,
      fderiv ℝ (fun y => inner ℝ (cross (B y) (Z y)) (rperp o e y)) y ξ =
        fderiv ℝ (fun y => ‖rotationField o e y‖ ^ 2 *
          (K - P * ‖rotationField o e y‖ ^ 2 / 2)) y ξ +
        ‖rotationField o e y‖ ^ 2 * (K₁ - P₁ * ‖rotationField o e y‖ ^ 2 / 2) *
          inner ℝ (cross (B y) (Z y)) ξ :=
  first_integral_jet_of_flat V B p s I X M N Φ Z o e t₀ hset hknown hjet
    (fun _ hy => ⟨fderiv_fluxRemainder hset hjet hy, fderiv_fderiv_fluxRemainder hset hjet hy⟩)
    w P A F₀ K hw hP hA hF₀ hS

/-- **B.1–B.2 at one point of the join**: `𝓑(x(y)) = 0`. -/
theorem profile_pointwise {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    {X : ℝ → ℝ × ℝ → E3} {M N : ℤ} {Φ : ℝ → E3 → E3} {Z : E3 → E3} {o e : E3} {t₀ : ℝ}
    (hset : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hknown : MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e)
    (hjet : HasFluxStrengthJet B X t₀ 1)
    {w P A F₀ K K₁ P₁ : ℝ} (hw : w ≠ 0)
    (hS : ∀ y ∈ leaf V s t₀, 0 < ‖rotationField o e y‖ ∧
      cross (B y) (Z y) = w • gradient s y ∧
      gradient (fun a => p a + strengthSq B a / 2) y = P • cross (B y) (Z y) ∧
      angularPairing B Z y = A ∧ strengthSq B y = F₀ ∧
      inner ℝ (cross (B y) (Z y)) (gradient (fun y => ‖rotationField o e y‖) y) =
        ‖rotationField o e y‖ * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ∧
      inner ℝ (cross (B y) (Z y)) e ^ 2 =
        ‖rotationField o e y‖ ^ 2 * F₀ - A ^ 2 -
          ‖rotationField o e y‖ ^ 2 * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ^ 2)
    (hfi : ∀ y ∈ leaf V s t₀, ∀ ξ : E3,
      fderiv ℝ (fun y => inner ℝ (cross (B y) (Z y)) (rperp o e y)) y ξ =
        fderiv ℝ (fun y => ‖rotationField o e y‖ ^ 2 *
          (K - P * ‖rotationField o e y‖ ^ 2 / 2)) y ξ +
        ‖rotationField o e y‖ ^ 2 * (K₁ - P₁ * ‖rotationField o e y‖ ^ 2 / 2) *
          inner ℝ (cross (B y) (Z y)) ξ)
    {y : E3} (hy : y ∈ leaf V s t₀) :
    profilePoly F₀ (deriv (fun t => strengthSq B (X t 0)) t₀ / w) K P A K₁ P₁
      (deriv (fun t => angularPairing B Z (X t 0)) t₀ / w) (‖rotationField o e y‖ ^ 2) = 0 := by
  obtain ⟨hρ, hG, -, hAy, hFy, hK, hGz⟩ := hS y hy
  have hV : IsOpen V := hset.band.label.isOpen
  have hs : ContDiffOn ℝ ∞ s V := hset.band.label.smooth
  have hreg : ∀ x ∈ V, gradient s x ≠ 0 := hset.band.label.regular
  have hI : IsOpen I := hset.band.label.interval_open
  have he : ‖e‖ = 1 := hset.unit
  have hB : ContDiffOn ℝ ∞ B V := hset.band.equilibrium.field_smooth
  have hZs : ContDiffOn ℝ ∞ Z V := hset.translation.action.generator_smooth
  have hfam := hset.translation.family
  have ht₀ := hset.mem
  have hX := hfam.chart t₀ ht₀
  obtain ⟨hZR, hDZR⟩ := rot_eq_on_join hset hknown y hy
  have hBd : DifferentiableAt ℝ B y := diffAt_of_smooth hV hB hy.1
  have hZd : DifferentiableAt ℝ Z y := diffAt_of_smooth hV hZs hy.1
  have hGd : DifferentiableAt ℝ (fun y => cross (B y) (Z y)) y :=
    ZeroMoment.differentiableAt_cross hBd hZd
  have hRne : rotationField o e y ≠ 0 := norm_pos_iff.1 hρ
  -- B4.1a: `⟨B, Z⟩ = A(s)` and `B × Z = w(s) ∇s` on `V`
  obtain ⟨-, Af, wf, -, hwsm, hAw, -⟩ :=
    (FamilyTranslation.proof V B p s I hset.band X hfam M N hset.translation.coprime).2 Φ Z
      hset.translation
  set x := ‖rotationField o e y‖ ^ 2 with hx
  have hx0 : 0 < x := by positivity
  set rp := rperp o e y with hrp
  set Gv := cross (B y) (Z y) with hGv
  -- `f(y) = ⟨G, r⊥⟩ = x U`
  have hf0 : inner ℝ Gv rp = x * (K - P * x / 2) := by
    have h1 : inner ℝ rp Gv / ‖rotationField o e y‖ =
        ‖rotationField o e y‖ * (K - P * x / 2) := by
      rw [← fderiv_rho_apply he hRne, fderiv_eq_inner_gradient, real_inner_comm]; exact hK
    rw [div_eq_iff hρ.ne'] at h1
    rw [real_inner_comm, h1, hx]; ring
  -- the normal derivatives of `F` and `⟨B, Z⟩`
  have hFsm : ContDiffOn ℝ ∞ (strengthSq B) V := by
    have : strengthSq B = fun y => ‖B y‖ ^ 2 := rfl
    rw [this]; exact hB.norm_sq ℝ
  have hgF := gradient_eq_deriv_smul hV hs hreg hI ht₀ hfam hFsm
    (fun u u' => by simpa [iteratedDeriv_zero] using hjet 0 (Nat.zero_le 1) u u')
    (fun u u' => by simpa [iteratedDeriv_one] using hjet 1 le_rfl u u') y hy
  have hAsm : ContDiffOn ℝ ∞ (angularPairing B Z) V := by
    have : angularPairing B Z = fun y => inner ℝ (B y) (Z y) := rfl
    rw [this]; exact hB.inner ℝ hZs
  have hAev : ∀ u : ℝ × ℝ, (fun t => angularPairing B Z (X t u)) =ᶠ[𝓝 t₀] Af := by
    intro u
    filter_upwards [hI.mem_nhds ht₀] with t ht
    have hm := chart_mem (hfam.chart t ht) u
    rw [(hAw _ hm.1).1, hm.2]
  have hAy' : ∀ u, angularPairing B Z (X t₀ u) = A := fun u => (hS _ (chart_mem hX u)).2.2.2.1
  have hgA := gradient_eq_deriv_smul hV hs hreg hI ht₀ hfam hAsm
    (fun u u' => by rw [hAy' u, hAy' u'])
    (fun u u' => by rw [(hAev u).deriv_eq, (hAev u').deriv_eq]) y hy
  set lF := deriv (fun t => strengthSq B (X t 0)) t₀ with hlF
  set lA := deriv (fun t => angularPairing B Z (X t 0)) t₀ with hlA
  have hsrp : inner ℝ (gradient s y) rp = x * (K - P * x / 2) / w := by
    rw [eq_div_iff hw, ← hf0, hG, real_inner_smul_left]; ring
  -- `|Z|² = x` and `⟨Z, DZ r⊥⟩ = x` at `y`
  have hZ2y : ‖Z y‖ ^ 2 = x := by rw [hZR]
  have hZZ : inner ℝ (Z y) (fderiv ℝ Z y rp) = x := by
    have h1 := fderiv_x_apply (o := o) he y rp
    rw [(hasFDerivAt_x o e y).fderiv] at h1
    simp only [ContinuousLinearMap.smul_apply, ContinuousLinearMap.comp_apply,
      innerSL_apply_apply, crossLeftCLM_apply, nsmul_eq_mul] at h1
    rw [hZR, hDZR, fderiv_rot_apply]
    rw [hrp, inner_rperp_self he] at h1
    push_cast at h1
    linarith
  -- Lagrange's identity `|Z|² F = ⟨B, Z⟩² + |G|²`, differentiated along `r⊥`
  have hlagf : (fun y => ‖Z y‖ ^ 2 * strengthSq B y) =
      fun y => angularPairing B Z y ^ 2 + ‖cross (B y) (Z y)‖ ^ 2 := by
    funext y'
    rw [strengthSq, angularPairing, mul_comm]
    exact norm_sq_mul_norm_sq_eq (B y') (Z y')
  have hFd : DifferentiableAt ℝ (strengthSq B) y := diffAt_of_smooth hV hFsm hy.1
  have hAd : DifferentiableAt ℝ (angularPairing B Z) y := diffAt_of_smooth hV hAsm hy.1
  have hLd : HasFDerivAt (fun y => ‖Z y‖ ^ 2 * strengthSq B y)
      (‖Z y‖ ^ 2 • fderiv ℝ (strengthSq B) y +
        strengthSq B y • (2 • (innerSL ℝ (Z y)).comp (fderiv ℝ Z y))) y :=
    hZd.hasFDerivAt.norm_sq.mul hFd.hasFDerivAt
  have hRd : HasFDerivAt (fun y => angularPairing B Z y ^ 2 + ‖cross (B y) (Z y)‖ ^ 2)
      (((2 : ℕ) • angularPairing B Z y ^ (2 - 1)) • fderiv ℝ (angularPairing B Z) y +
        2 • (innerSL ℝ Gv).comp (fderiv ℝ (fun y => cross (B y) (Z y)) y)) y :=
    (hAd.hasFDerivAt.pow 2).add hGd.hasFDerivAt.norm_sq
  rw [← hlagf] at hRd
  have e1 := congrArg (fun L => L rp) (hLd.unique hRd)
  simp only [ContinuousLinearMap.add_apply, ContinuousLinearMap.smul_apply,
    ContinuousLinearMap.comp_apply, innerSL_apply_apply, smul_eq_mul, nsmul_eq_mul] at e1
  rw [hZ2y, hFy, hAy, hZZ, fderiv_eq_inner_gradient (strengthSq B) y rp, hgF,
    fderiv_eq_inner_gradient (angularPairing B Z) y rp, hgA, real_inner_smul_left,
    real_inner_smul_left, hsrp] at e1
  -- `⟨G, DG r⊥⟩ = ⟨DG G, r⊥⟩`: `G = w(s) ∇s` near `y`
  have hGev : (fun y => cross (B y) (Z y)) =ᶠ[𝓝 y] fun y => wf (s y) • gradient s y := by
    filter_upwards [hV.mem_nhds hy.1] with y' hy'
    exact (hAw y' hy').2
  have hDG : fderiv ℝ (fun y => cross (B y) (Z y)) y =
      fderiv ℝ (fun y => wf (s y) • gradient s y) y := hGev.fderiv_eq
  have hwd : DifferentiableAt ℝ wf (s y) := by
    rw [hy.2]; exact (hwsm.contDiffAt (hI.mem_nhds ht₀)).differentiableAt (by simp)
  have hs2 : ContDiffAt ℝ 2 s y := (hs.contDiffAt (hV.mem_nhds hy.1)).of_le (by simp)
  have hsym : inner ℝ Gv (fderiv ℝ (fun y => cross (B y) (Z y)) y rp) =
      inner ℝ (fderiv ℝ (fun y => cross (B y) (Z y)) y Gv) rp := by
    rw [hDG, real_inner_comm, inner_fderiv_smul_gradient_comm hwd hs2]
  rw [hsym] at e1
  -- the first integral along `G`
  have hfi' := hfi y hy Gv
  have hrd : DifferentiableAt ℝ (rperp o e) y := (hasFDerivAt_rperp o e y).differentiableAt
  rw [fderiv_inner_apply ℝ hGd hrd, fderiv_rperp_apply] at hfi'
  have hxfun : (fun y => ‖rotationField o e y‖ ^ 2 * (K - P * ‖rotationField o e y‖ ^ 2 / 2)) =
      fun y => K * ‖rotationField o e y‖ ^ 2 - P / 2 * (‖rotationField o e y‖ ^ 2) ^ 2 := by
    funext y'; ring
  have hxd : HasFDerivAt (fun y => ‖rotationField o e y‖ ^ 2)
      (fderiv ℝ (fun y => ‖rotationField o e y‖ ^ 2) y) y := (differentiableAt_x o e y).hasFDerivAt
  have hpd : HasFDerivAt
      (fun y => ‖rotationField o e y‖ ^ 2 * (K - P * ‖rotationField o e y‖ ^ 2 / 2))
      (K • fderiv ℝ (fun y => ‖rotationField o e y‖ ^ 2) y -
        (P / 2) • (((2 : ℕ) • (‖rotationField o e y‖ ^ 2) ^ (2 - 1)) •
          fderiv ℝ (fun y => ‖rotationField o e y‖ ^ 2) y)) y := by
    rw [hxfun]; exact (hxd.const_mul K).sub ((hxd.pow 2).const_mul (P / 2))
  rw [hpd.fderiv] at hfi'
  simp only [ContinuousLinearMap.sub_apply, ContinuousLinearMap.smul_apply, smul_eq_mul,
    nsmul_eq_mul] at hfi'
  rw [fderiv_x_apply (o := o) he y Gv, inner_sub_right, real_inner_smul_right,
    real_inner_self_eq_norm_sq, ← hrp, ← hGv, ← hx, real_inner_comm Gv rp, hf0] at hfi'
  -- `|G|² = x F₀ - A²`
  have hG2 : ‖Gv‖ ^ 2 = x * F₀ - A ^ 2 := by
    have h1 := norm_sq_mul_norm_sq_eq (B y) (Z y)
    have hF' : ‖B y‖ ^ 2 = F₀ := hFy
    have hA' : inner ℝ (B y) (Z y) = A := hAy
    rw [hF', hA', hZ2y] at h1
    linarith
  have hGz' : inner ℝ Gv e ^ 2 = x * F₀ - A ^ 2 - x * (K - P * x / 2) ^ 2 := hGz
  norm_num at e1 hfi'
  have key : x * profilePoly F₀ (lF / w) K P A K₁ P₁ (lA / w) x = 0 := by
    unfold profilePoly
    linear_combination (-1 : ℝ) * e1 - 2 * hfi' + (2 - 2 * x * (K₁ - P₁ * x / 2)) * hG2 -
      2 * hGz'
  exact (mul_eq_zero.1 key).resolve_left hx0.ne'

/-- A quadratic vanishing on a nondegenerate interval is zero (three points, Vandermonde). -/
theorem quadratic_coeffs_zero {q₀ q₁ q₂ a b : ℝ} (hab : a < b)
    (h : ∀ r ∈ Set.Icc a b, q₀ + q₁ * r + q₂ * r ^ 2 = 0) : q₀ = 0 ∧ q₁ = 0 ∧ q₂ = 0 := by
  have ha := h a ⟨le_rfl, hab.le⟩
  have hm := h ((a + b) / 2) ⟨by linarith, by linarith⟩
  have hb := h b ⟨hab.le, le_rfl⟩
  have l1 : q₁ + q₂ * (a + (a + b) / 2) = 0 := by
    have : (a - (a + b) / 2) * (q₁ + q₂ * (a + (a + b) / 2)) = 0 := by linear_combination ha - hm
    exact (mul_eq_zero.1 this).resolve_left (by intro h; linarith)
  have l2 : q₁ + q₂ * ((a + b) / 2 + b) = 0 := by
    have : ((a + b) / 2 - b) * (q₁ + q₂ * ((a + b) / 2 + b)) = 0 := by linear_combination hm - hb
    exact (mul_eq_zero.1 this).resolve_left (by intro h; linarith)
  have h2 : q₂ = 0 := by
    have : (a - b) * q₂ = 0 := by linear_combination l1 - l2
    exact (mul_eq_zero.1 this).resolve_left (by intro h; linarith)
  have h1 : q₁ = 0 := by rw [h2] at l1; linarith
  have h0 : q₀ = 0 := by rw [h1, h2] at ha; linarith
  exact ⟨h0, h1, h2⟩

/-- **B.3**: the profile equations (B) at the join, for some `K₁, P₁` (from
`first_integral_jet`), with `Φ₁ = λ_F / w` and `A₁ = λ_A / w`. -/
theorem profile_rows_geom (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3) (t₀ : ℝ)
    (hset : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hknown : MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e)
    (hjet : HasFluxStrengthJet B X t₀ 2)
    (w P A F₀ K a b : ℝ) (hw : w ≠ 0) (hP : P ≠ 0) (hA : A ≠ 0) (hF₀ : 0 < F₀)
    (hS : ∀ y ∈ leaf V s t₀, 0 < ‖rotationField o e y‖ ∧
      cross (B y) (Z y) = w • gradient s y ∧
      gradient (fun a => p a + strengthSq B a / 2) y = P • cross (B y) (Z y) ∧
      angularPairing B Z y = A ∧ strengthSq B y = F₀ ∧
      inner ℝ (cross (B y) (Z y)) (gradient (fun y => ‖rotationField o e y‖) y) =
        ‖rotationField o e y‖ * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ∧
      inner ℝ (cross (B y) (Z y)) e ^ 2 =
        ‖rotationField o e y‖ ^ 2 * F₀ - A ^ 2 -
          ‖rotationField o e y‖ ^ 2 * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ^ 2)
    (hab : a < b)
    (himg : (fun y => ‖rotationField o e y‖ ^ 2) '' leaf V s t₀ = Set.Icc a b) :
    ∃ K₁ P₁ : ℝ, ProfileRows F₀ (deriv (fun t => strengthSq B (X t 0)) t₀ / w) K P A K₁ P₁
      (deriv (fun t => angularPairing B Z (X t 0)) t₀ / w) := by
  obtain ⟨K₁, P₁, hfi⟩ := first_integral_jet V B p s I X M N Φ Z o e t₀ hset hknown hjet
    w P A F₀ K hw hP hA hF₀ hS
  have hjet1 : HasFluxStrengthJet B X t₀ 1 := fun j hj u u' => hjet j (by omega) u u'
  set Φ₁ := deriv (fun t => strengthSq B (X t 0)) t₀ / w
  set A₁ := deriv (fun t => angularPairing B Z (X t 0)) t₀ / w
  have hall : ∀ r ∈ Set.Icc a b,
      (2 * K ^ 2 - 2 * A ^ 2 * K₁ - 2 * F₀ + 2 * A * A₁ * K) +
        (-4 * K * P + 2 * K₁ * F₀ + P₁ * A ^ 2 - Φ₁ * K - A * A₁ * P) * r +
        (3 / 2 * P ^ 2 - P₁ * F₀ + 1 / 2 * Φ₁ * P) * r ^ 2 = 0 := by
    intro r hr
    rw [← himg] at hr
    obtain ⟨y, hy, rfl⟩ := hr
    have := profile_pointwise hset hknown hjet1 hw hS hfi hy
    unfold profilePoly at this
    linear_combination this
  obtain ⟨h0, h1, h2⟩ := quadratic_coeffs_zero hab hall
  exact ⟨K₁, P₁, h2, h1, h0⟩

end QS.JoinShear
