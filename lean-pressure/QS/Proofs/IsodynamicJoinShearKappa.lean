module

public import QS.Defs.FamilyTranslation
public import QS.Proofs.IsodynamicJoinGeometryLocal
public import QS.Proofs.IsodynamicJoinShearFlux
import QS.Proofs.FamilyTranslation
import QS.Proofs.IsodynamicJoinGeometry
import QS.Proofs.IsodynamicJoinGeometryLeaf
import QS.Proofs.ZeroMomentBracketCross
import QS.Lib.Vector3
import Mathlib.Analysis.Calculus.FDeriv.Symmetric
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Comp
import Mathlib.Analysis.Calculus.FDeriv.CompCLM
import Mathlib.Analysis.Calculus.Deriv.Basic
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

/-! **Step A** of M286 `J2_leanready.md` §2 (A.3–A.5), lane M322: the normal derivative
`Xκ` of `κ = f/x + Q(s) x/2` is one constant on the join.

* `kappa_force_jet` (A.1–A.2, **open**): a force profile `Q` (`Q(t₀) = P`, `C²`) with `D(Bκ) = 0`
  on the join.
* `kappa_rotation_jet` (proved): `D(Zκ) = 0` on the join. On the known side `Z = R`, and
  `Zκ = 0` there (`Df(Z) = 0` from `B × Z = w(s) ∇s`, `⟨B × Z, Z⟩ = 0` and `DZ r⊥ = R = Z`;
  `Zx = 0`; `Zs = 0`). `D(Zκ)` is continuous and the join is a limit of the known side (M286 A.5,
  first half, and Cl).
* `kappa_normal_const_of_jets` (A.4–A.5, proved): with `m = ∇s/|∇s|²` and `ψ = Dκ m`,
  `Dψ(W) = D(Wκ)(m) + Dκ(Dm W - DW m)` for `W = B, Z` (symmetric `D²κ`), and
  `Ds(Dm W) = Ds(DW m)` because `Ds m = 1` and `Ds W = 0` (symmetric `D²s`). On the join
  `Dκ = c Ds` (A.3), so `Dψ` kills `B` and `Z`, hence the tangent plane, and `ψ` is constant
  through the chart. This is M286 A.4 without the explicit `μ`, `ν`. -/

public section

namespace QS.JoinShear

open Set Filter Topology QS.IsodynamicJoin
open scoped ContDiff

/-- `κ = f / x + Q(s) x / 2`: M286 §2's `κ = Ψ_ρ/ρ + P(Ψ) x/2`, with `f = ⟨B × Z, r⊥⟩ = ρ Ψ_ρ`
(`B × Z = ∇Ψ` on `V`) and the force profile `P(Ψ) = Q(s)` written in the label. -/
@[expose] noncomputable def kappa (B Z : E3 → E3) (s : E3 → ℝ) (o e : E3) (Q : ℝ → ℝ) (y : E3) :
    ℝ :=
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

/-- **A.3**: `κ = K` on the join. -/
theorem kappa_eq_on_join {o e : E3} (he : ‖e‖ = 1) {V : Set E3} {B Z : E3 → E3} {s : E3 → ℝ}
    {t₀ P K : ℝ} {Q : ℝ → ℝ} (hρ : ∀ y ∈ leaf V s t₀, 0 < ‖rotationField o e y‖)
    (hK : ∀ y ∈ leaf V s t₀,
      inner ℝ (cross (B y) (Z y)) (gradient (fun y => ‖rotationField o e y‖) y) =
        ‖rotationField o e y‖ * (K - P * ‖rotationField o e y‖ ^ 2 / 2))
    (hQ0 : Q t₀ = P) : ∀ y ∈ leaf V s t₀, kappa B Z s o e Q y = K := by
  intro y hy
  have hx : ‖rotationField o e y‖ ^ 2 ≠ 0 := by have := hρ y hy; positivity
  have hr : ‖rotationField o e y‖ ≠ 0 := (hρ y hy).ne'
  simp only [kappa, hy.2, hQ0, inner_rperp_eq_of_rho he (hρ y hy) (hK y hy)]
  field_simp
  ring

/-- **A.1–A.2** (M286 §2), given L0 (`hflat`): **open**. The force profile `Q` (M286's
`P(Ψ) = p'(Ψ) + Φ'(Ψ)/2` in the label; `C²` near `t₀`, `Q(t₀) = P`) has `D(Bκ) = 0` on the join.
Source: the vertical force balance `Bκ = -∂_z r / 2` on the known side (A.1, an identity for
fields of the form (F)), closure transfer (Cl), and `D∇r = 0` on the join (L0). -/
theorem kappa_force_jet (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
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
    ∃ Q : ℝ → ℝ, ContDiffAt ℝ 2 Q t₀ ∧ Q t₀ = P ∧ ∀ y ∈ leaf V s t₀,
      fderiv ℝ (fun y => fderiv ℝ (kappa B Z s o e Q) y (B y)) y = 0 := sorry

/-! ### Regularity -/

theorem contDiff_rot' (o e : E3) : ContDiff ℝ ∞ (rotationField o e) := by
  rw [← contDiffOn_univ]
  exact contDiffOn_cross (X := fun _ : E3 => e) (Y := fun y : E3 => y - o) contDiffOn_const
    (contDiffOn_id.sub contDiffOn_const)

theorem contDiff_rperp (o e : E3) : ContDiff ℝ ∞ (rperp o e) := by
  have h1 : ContDiff ℝ ∞ (fun y : E3 => y - o) := contDiff_id.sub contDiff_const
  exact h1.sub ((h1.inner ℝ contDiff_const).smul contDiff_const)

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


variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {X : ℝ → ℝ × ℝ → E3} {M N : ℤ}
  {Φ : ℝ → E3 → E3} {Z : E3 → E3} {o e : E3} {t₀ : ℝ}

theorem contDiffOn_flux (hset : FrontierSetting V B p s I X M N Φ Z o e t₀) :
    ContDiffOn ℝ ∞ (fun y => inner ℝ (cross (B y) (Z y)) (rperp o e y)) V :=
  (contDiffOn_cross hset.band.equilibrium.field_smooth
    hset.translation.action.generator_smooth).inner ℝ (contDiff_rperp o e).contDiffOn

theorem contDiffAt_kappa (hset : FrontierSetting V B p s I X M N Φ Z o e t₀) {Q : ℝ → ℝ}
    (hQ : ContDiffAt ℝ 2 Q t₀) {y : E3} (hy : y ∈ leaf V s t₀)
    (hρ : 0 < ‖rotationField o e y‖) : ContDiffAt ℝ 2 (kappa B Z s o e Q) y := by
  have hV := hset.band.label.isOpen
  have hf : ContDiffAt ℝ 2 (fun y => inner ℝ (cross (B y) (Z y)) (rperp o e y)) y :=
    ((contDiffOn_flux hset).contDiffAt (hV.mem_nhds hy.1)).of_le (by simp)
  have hx : ContDiffAt ℝ 2 (fun y => ‖rotationField o e y‖ ^ 2) y :=
    ((contDiff_rot' o e).contDiffAt.norm_sq ℝ).of_le (by simp)
  have hs : ContDiffAt ℝ 2 s y :=
    (hset.band.label.smooth.contDiffAt (hV.mem_nhds hy.1)).of_le (by simp)
  have hQs : ContDiffAt ℝ 2 (fun y => Q (s y)) y := by
    have h : ContDiffAt ℝ 2 Q (s y) := by rw [hy.2]; exact hQ
    exact h.comp y hs
  have hx0 : ‖rotationField o e y‖ ^ 2 ≠ 0 := by positivity
  exact (hf.div hx hx0).add ((hQs.mul hx).div_const 2)

theorem differentiableAt_gradient (hV : IsOpen V) (hs : ContDiffOn ℝ ∞ s V) {y : E3}
    (hy : y ∈ V) : DifferentiableAt ℝ (gradient s) y := by
  have hs2 : ContDiffAt ℝ 2 s y := (hs.contDiffAt (hV.mem_nhds hy)).of_le (by simp)
  have hdD : DifferentiableAt ℝ (fderiv ℝ s) y :=
    (hs2.fderiv_right (m := 1) (by norm_num)).differentiableAt (by norm_num)
  let T : (E3 →L[ℝ] ℝ) →L[ℝ] E3 :=
    (InnerProductSpace.toDual ℝ E3).symm.toContinuousLinearEquiv.toContinuousLinearMap
  have hg : gradient s = fun y => T (fderiv ℝ s y) := rfl
  rw [hg]; exact T.differentiableAt.comp y hdD

/-- The unit normal field `m = ∇s / |∇s|²`, with `Ds m = 1`. -/
noncomputable def normalField (s : E3 → ℝ) (y : E3) : E3 :=
  (‖gradient s y‖ ^ 2)⁻¹ • gradient s y

theorem differentiableAt_normalField (hV : IsOpen V) (hs : ContDiffOn ℝ ∞ s V)
    (hreg : ∀ x ∈ V, gradient s x ≠ 0) {y : E3} (hy : y ∈ V) :
    DifferentiableAt ℝ (normalField s) y := by
  have hg := differentiableAt_gradient hV hs hy
  have hne : ‖gradient s y‖ ^ 2 ≠ 0 := pow_ne_zero 2 (norm_ne_zero_iff.2 (hreg y hy))
  exact ((hg.norm_sq ℝ).fun_inv hne).smul hg

theorem fderiv_normalField_eq_one (hreg : ∀ x ∈ V, gradient s x ≠ 0) {y : E3} (hy : y ∈ V) :
    fderiv ℝ s y (normalField s y) = 1 := by
  have hne : ‖gradient s y‖ ^ 2 ≠ 0 := pow_ne_zero 2 (norm_ne_zero_iff.2 (hreg y hy))
  rw [fderiv_eq_inner_gradient, normalField, real_inner_smul_right, real_inner_self_eq_norm_sq,
    inv_mul_cancel₀ hne]

/-! ### The commutator (A.4) -/

/-- `Ds(Dm W) = Ds(DW m)` for a field `W` tangent to the leaves: `Ds m = 1`, `Ds W = 0`, and
`D²s` is symmetric. -/
theorem fderiv_s_bracket (hV : IsOpen V) (hs : ContDiffOn ℝ ∞ s V)
    (hreg : ∀ x ∈ V, gradient s x ≠ 0) {W : E3 → E3} (hWt : ∀ x ∈ V, fderiv ℝ s x (W x) = 0)
    {y : E3} (hy : y ∈ V) (hWd : DifferentiableAt ℝ W y) :
    fderiv ℝ s y (fderiv ℝ (normalField s) y (W y)) =
      fderiv ℝ s y (fderiv ℝ W y (normalField s y)) := by
  have hs2 : ContDiffAt ℝ 2 s y := (hs.contDiffAt (hV.mem_nhds hy)).of_le (by simp)
  have hdD : DifferentiableAt ℝ (fderiv ℝ s) y :=
    (hs2.fderiv_right (m := 1) (by norm_num)).differentiableAt (by norm_num)
  have hsymm := hs2.isSymmSndFDerivAt (by simp [minSmoothness_of_isRCLikeNormedField])
  have hmd := differentiableAt_normalField hV hs hreg hy
  have h1 : (fderiv ℝ s y).comp (fderiv ℝ W y) + (fderiv ℝ (fderiv ℝ s) y).flip (W y) = 0 :=
    (hdD.hasFDerivAt.clm_apply hWd.hasFDerivAt).unique
      ((hasFDerivAt_const (0 : ℝ) y).congr_of_eventuallyEq
        (Filter.eventually_of_mem (hV.mem_nhds hy) fun x hx => hWt x hx))
  have h2 : (fderiv ℝ s y).comp (fderiv ℝ (normalField s) y) +
      (fderiv ℝ (fderiv ℝ s) y).flip (normalField s y) = 0 :=
    (hdD.hasFDerivAt.clm_apply hmd.hasFDerivAt).unique
      ((hasFDerivAt_const (1 : ℝ) y).congr_of_eventuallyEq
        (Filter.eventually_of_mem (hV.mem_nhds hy) fun x hx => fderiv_normalField_eq_one hreg hx))
  have e1 := congrArg (fun L : E3 →L[ℝ] ℝ => L (normalField s y)) h1
  have e2 := congrArg (fun L : E3 →L[ℝ] ℝ => L (W y)) h2
  simp only [ContinuousLinearMap.add_apply, ContinuousLinearMap.comp_apply,
    ContinuousLinearMap.flip_apply, ContinuousLinearMap.zero_apply] at e1 e2
  rw [hsymm (W y) (normalField s y)] at e2
  linarith

/-- **A.4**: `D(Dκ m)(W) = D(Dκ W)(m)` at a point where `Dκ = c Ds`, for `W` tangent to the
leaves. -/
theorem fderiv_normal_comm (hV : IsOpen V) (hs : ContDiffOn ℝ ∞ s V)
    (hreg : ∀ x ∈ V, gradient s x ≠ 0) {W : E3 → E3} (hWt : ∀ x ∈ V, fderiv ℝ s x (W x) = 0)
    {y : E3} (hy : y ∈ V) (hWd : DifferentiableAt ℝ W y) {κ : E3 → ℝ}
    (hκ : ContDiffAt ℝ 2 κ y) {c : ℝ} (hc : ∀ v, fderiv ℝ κ y v = c * fderiv ℝ s y v) :
    fderiv ℝ (fun y => fderiv ℝ κ y (normalField s y)) y (W y) =
      fderiv ℝ (fun y => fderiv ℝ κ y (W y)) y (normalField s y) := by
  have hdK : DifferentiableAt ℝ (fderiv ℝ κ) y :=
    (hκ.fderiv_right (m := 1) (by norm_num)).differentiableAt (by norm_num)
  have hsymm := hκ.isSymmSndFDerivAt (by simp [minSmoothness_of_isRCLikeNormedField])
  have hmd := differentiableAt_normalField hV hs hreg hy
  rw [(hdK.hasFDerivAt.clm_apply hmd.hasFDerivAt).fderiv,
    (hdK.hasFDerivAt.clm_apply hWd.hasFDerivAt).fderiv]
  simp only [ContinuousLinearMap.add_apply, ContinuousLinearMap.comp_apply,
    ContinuousLinearMap.flip_apply]
  rw [hc, hc, fderiv_s_bracket hV hs hreg hWt hy hWd, hsymm (W y) (normalField s y)]

/-- `|u × v|² ξ = ⟨ξ × v, u × v⟩ u + ⟨u × ξ, u × v⟩ v + ⟨ξ, u × v⟩ u × v`. -/
theorem smul_eq_comb_cross (u v ξ : E3) :
    ‖cross u v‖ ^ 2 • ξ = inner ℝ (cross ξ v) (cross u v) • u +
      inner ℝ (cross u ξ) (cross u v) • v + inner ℝ ξ (cross u v) • cross u v := by
  apply E3.ext3 <;>
    simp only [cross_apply_zero, cross_apply_one, cross_apply_two, inner_eq_sum3,
      norm_sq_eq_sum3, PiLp.add_apply, PiLp.smul_apply, smul_eq_mul] <;> ring

/-- **A.4–A.5** (M286 §2): from `D(Bκ) = 0` and `D(Zκ) = 0` on the join, `Xκ` is one constant
there. -/
theorem kappa_normal_const_of_jets (hset : FrontierSetting V B p s I X M N Φ Z o e t₀)
    {w P K : ℝ} (hw : w ≠ 0) (hρ : ∀ y ∈ leaf V s t₀, 0 < ‖rotationField o e y‖)
    (hG : ∀ y ∈ leaf V s t₀, cross (B y) (Z y) = w • gradient s y)
    (hK : ∀ y ∈ leaf V s t₀,
      inner ℝ (cross (B y) (Z y)) (gradient (fun y => ‖rotationField o e y‖) y) =
        ‖rotationField o e y‖ * (K - P * ‖rotationField o e y‖ ^ 2 / 2))
    {Q : ℝ → ℝ} (hQ : ContDiffAt ℝ 2 Q t₀) (hQ0 : Q t₀ = P)
    (hBj : ∀ y ∈ leaf V s t₀, fderiv ℝ (fun y => fderiv ℝ (kappa B Z s o e Q) y (B y)) y = 0)
    (hZj : ∀ y ∈ leaf V s t₀, fderiv ℝ (fun y => fderiv ℝ (kappa B Z s o e Q) y (Z y)) y = 0) :
    ∃ K₁ : ℝ, ∀ y ∈ leaf V s t₀,
      inner ℝ (gradient (kappa B Z s o e Q) y) (cross (B y) (Z y)) =
        K₁ * ‖cross (B y) (Z y)‖ ^ 2 := by
  have hV : IsOpen V := hset.band.label.isOpen
  have hs : ContDiffOn ℝ ∞ s V := hset.band.label.smooth
  have hreg : ∀ x ∈ V, gradient s x ≠ 0 := hset.band.label.regular
  have he : ‖e‖ = 1 := hset.unit
  have hBs : ContDiffOn ℝ ∞ B V := hset.band.equilibrium.field_smooth
  have hZs : ContDiffOn ℝ ∞ Z V := hset.translation.action.generator_smooth
  have hfam := hset.translation.family
  have hX := hfam.chart t₀ hset.mem
  obtain ⟨hZt0, -⟩ := (FamilyTranslation.proof V B p s I hset.band X hfam M N
    hset.translation.coprime).2 Φ Z hset.translation
  have hZt : ∀ x ∈ V, fderiv ℝ s x (Z x) = 0 := fun x hx => (hZt0 x hx 0).2.1
  have hBt : ∀ x ∈ V, fderiv ℝ s x (B x) = 0 := fun x hx => by
    rw [fderiv_eq_inner_gradient, real_inner_comm]; exact hset.band.label.tangent x hx
  set κ := kappa B Z s o e Q with hκdef
  have hκK : ∀ y ∈ leaf V s t₀, κ y = K := kappa_eq_on_join he hρ hK hQ0
  set ψ := fun y => fderiv ℝ κ y (normalField s y) with hψ
  -- `Dψ` kills the tangent plane of the join
  have hψ0 : ∀ y ∈ leaf V s t₀, ∀ ξ, inner ℝ (gradient s y) ξ = 0 → fderiv ℝ ψ y ξ = 0 := by
    intro y hy ξ hξ
    have hκ2 := contDiffAt_kappa hset hQ hy (hρ y hy)
    have hκd : DifferentiableAt ℝ κ y := hκ2.differentiableAt (by norm_num)
    have hgκ := gradient_eq_smul_of_const hV hs hreg hX hy hκd
      (fun y' hy' => by rw [hκK y' hy', hκK y hy])
    set c := inner ℝ (gradient κ y) (gradient s y) / ‖gradient s y‖ ^ 2 with hcdef
    have hc : ∀ v, fderiv ℝ κ y v = c * fderiv ℝ s y v := fun v => by
      rw [fderiv_eq_inner_gradient κ, hgκ, real_inner_smul_left, ← fderiv_eq_inner_gradient]
    have hBd : DifferentiableAt ℝ B y := diffAt_of_smooth hV hBs hy.1
    have hZd : DifferentiableAt ℝ Z y := diffAt_of_smooth hV hZs hy.1
    have hψB : fderiv ℝ ψ y (B y) = 0 := by
      rw [hψ, fderiv_normal_comm hV hs hreg hBt hy.1 hBd hκ2 hc, hBj y hy]; simp
    have hψZ : fderiv ℝ ψ y (Z y) = 0 := by
      rw [hψ, fderiv_normal_comm hV hs hreg hZt hy.1 hZd hκ2 hc, hZj y hy]; simp
    have hid := smul_eq_comb_cross (B y) (Z y) ξ
    have hξG : inner ℝ ξ (cross (B y) (Z y)) = 0 := by
      rw [hG y hy, real_inner_smul_right, real_inner_comm, hξ, mul_zero]
    rw [hξG, zero_smul, add_zero] at hid
    have hGne : ‖cross (B y) (Z y)‖ ^ 2 ≠ 0 := by
      rw [hG y hy, norm_smul, mul_pow]
      exact mul_ne_zero (pow_ne_zero 2 (norm_ne_zero_iff.2 hw))
        (pow_ne_zero 2 (norm_ne_zero_iff.2 (hreg y hy.1)))
    have h := congrArg (fderiv ℝ ψ y) hid
    simp only [map_add, map_smul, hψB, hψZ, add_zero, smul_eq_mul, mul_zero] at h
    exact (mul_eq_zero.1 h).resolve_left hGne
  -- `ψ` is constant on the join, through the chart
  have hψd : ∀ y ∈ leaf V s t₀, DifferentiableAt ℝ ψ y := by
    intro y hy
    have hκ2 := contDiffAt_kappa hset hQ hy (hρ y hy)
    have hdK : DifferentiableAt ℝ (fderiv ℝ κ) y :=
      (hκ2.fderiv_right (m := 1) (by norm_num)).differentiableAt (by norm_num)
    exact hdK.clm_apply (differentiableAt_normalField hV hs hreg hy.1)
  have hXd : ∀ u, DifferentiableAt ℝ (X t₀) u := fun u => hX.contDiff.differentiable (by simp) u
  have hconst : ∀ u u' : ℝ × ℝ, ψ (X t₀ u) = ψ (X t₀ u') := by
    have hgd : Differentiable ℝ (ψ ∘ X t₀) := fun u => (hψd _ (chart_mem hX u)).comp u (hXd u)
    have hg0 : ∀ u, fderiv ℝ (ψ ∘ X t₀) u = 0 := by
      intro u
      rw [fderiv_comp u (hψd _ (chart_mem hX u)) (hXd u)]
      refine ContinuousLinearMap.ext fun v => ?_
      simp only [ContinuousLinearMap.comp_apply, ContinuousLinearMap.zero_apply]
      apply hψ0 _ (chart_mem hX u)
      have hsd : DifferentiableAt ℝ s (X t₀ u) := diffAt_of_smooth hV hs (chart_mem hX u).1
      have h1 : fderiv ℝ (s ∘ X t₀) u = (fderiv ℝ s (X t₀ u)).comp (fderiv ℝ (X t₀) u) :=
        fderiv_comp u hsd (hXd u)
      have h2 : s ∘ X t₀ = fun _ => t₀ := funext fun u' => (chart_mem hX u').2
      rw [h2, fderiv_const_apply] at h1
      rw [← fderiv_eq_inner_gradient]
      exact (congrArg (fun L => L v) h1).symm
    intro u u'
    exact is_const_of_fderiv_eq_zero hgd hg0 u u'
  refine ⟨ψ (X t₀ 0) / w, fun y hy => ?_⟩
  obtain ⟨u, rfl⟩ := chart_surj hX hy
  have hne : ‖gradient s (X t₀ u)‖ ^ 2 ≠ 0 := pow_ne_zero 2 (norm_ne_zero_iff.2 (hreg _ hy.1))
  have hne' : ‖gradient s (X t₀ u)‖ ≠ 0 := norm_ne_zero_iff.2 (hreg _ hy.1)
  have hψv : ψ (X t₀ u) * ‖gradient s (X t₀ u)‖ ^ 2 =
      fderiv ℝ κ (X t₀ u) (gradient s (X t₀ u)) := by
    simp only [hψ, normalField, map_smul, smul_eq_mul]
    field_simp
  rw [← fderiv_eq_inner_gradient, hG _ hy, map_smul, smul_eq_mul, norm_smul, mul_pow,
    Real.norm_eq_abs, sq_abs, ← hψv, hconst u 0, div_mul_eq_mul_div, eq_div_iff hw]
  ring

/-! ### Rotation invariance on the known side -/

theorem inner_cross_right_self (u v : E3) : inner ℝ (cross u v) v = 0 := by
  simp only [inner_eq_sum3, cross_apply_zero, cross_apply_one, cross_apply_two]; ring

theorem inner_rot_axis (o e y : E3) : inner ℝ (rotationField o e y) e = 0 := by
  simp only [rotationField, inner_eq_sum3, cross_apply_zero, cross_apply_one, cross_apply_two]; ring

theorem cross_rperp (o e y : E3) : cross e (rperp o e y) = rotationField o e y := by
  apply E3.ext3 <;>
    simp only [rperp, rotationField, cross_apply_zero, cross_apply_one, cross_apply_two,
      PiLp.sub_apply, PiLp.smul_apply, smul_eq_mul] <;> ring

/-- Where `Z = R` near `y'`: `Df(Z) = 0` for `f = ⟨B × Z, r⊥⟩`. Uses `B × Z = w(s) ∇s` on `V`
(symmetric `D(B × Z)`), `⟨B × Z, Z⟩ = 0`, `DZ r⊥ = e × r⊥ = R = Z` and `⟨Z, e⟩ = 0`. -/
theorem fderiv_flux_Z_eq_zero (hset : FrontierSetting V B p s I X M N Φ Z o e t₀) {y : E3}
    (hy : y ∈ V) (hZR : Z =ᶠ[𝓝 y] rotationField o e) :
    fderiv ℝ (fun y => inner ℝ (cross (B y) (Z y)) (rperp o e y)) y (Z y) = 0 := by
  have hV : IsOpen V := hset.band.label.isOpen
  have hs : ContDiffOn ℝ ∞ s V := hset.band.label.smooth
  have hI : IsOpen I := hset.band.label.interval_open
  have hBs : ContDiffOn ℝ ∞ B V := hset.band.equilibrium.field_smooth
  have hZs : ContDiffOn ℝ ∞ Z V := hset.translation.action.generator_smooth
  obtain ⟨-, Af, wf, -, hwsm, hAw, -⟩ :=
    (FamilyTranslation.proof V B p s I hset.band X hset.translation.family M N
      hset.translation.coprime).2 Φ Z hset.translation
  have hBd : DifferentiableAt ℝ B y := diffAt_of_smooth hV hBs hy
  have hZd : DifferentiableAt ℝ Z y := diffAt_of_smooth hV hZs hy
  have hGd : DifferentiableAt ℝ (fun y => cross (B y) (Z y)) y :=
    ZeroMoment.differentiableAt_cross hBd hZd
  have hrd : DifferentiableAt ℝ (rperp o e) y := (hasFDerivAt_rperp o e y).differentiableAt
  have hZy : Z y = rotationField o e y := hZR.eq_of_nhds
  have hDZ : fderiv ℝ Z y = fderiv ℝ (rotationField o e) y := hZR.fderiv_eq
  -- symmetry of `D(B × Z)`
  have hsy : s y ∈ I := by rw [← hset.band.label.image_eq]; exact ⟨y, hy, rfl⟩
  have hWd : DifferentiableAt ℝ wf (s y) :=
    (hwsm.contDiffAt (hI.mem_nhds hsy)).differentiableAt (by simp)
  have hs2 : ContDiffAt ℝ 2 s y := (hs.contDiffAt (hV.mem_nhds hy)).of_le (by simp)
  have hGeq : (fun y => cross (B y) (Z y)) =ᶠ[𝓝 y] fun y => wf (s y) • gradient s y :=
    Filter.eventually_of_mem (hV.mem_nhds hy) fun x hx => (hAw x hx).2
  have hsymm : ∀ u v : E3, inner ℝ (fderiv ℝ (fun y => cross (B y) (Z y)) y u) v =
      inner ℝ (fderiv ℝ (fun y => cross (B y) (Z y)) y v) u := by
    intro u v
    rw [hGeq.fderiv_eq]
    exact inner_fderiv_smul_gradient_comm hWd hs2 u v
  -- `⟨B × Z, Z⟩ = 0`, differentiated along `r⊥`
  have hGZ : fderiv ℝ (fun y => inner ℝ (cross (B y) (Z y)) (Z y)) y (rperp o e y) = 0 := by
    have h : (fun y => inner ℝ (cross (B y) (Z y)) (Z y)) = fun _ => (0 : ℝ) :=
      funext fun y => inner_cross_right_self _ _
    rw [h, fderiv_const_apply]; rfl
  rw [fderiv_inner_apply ℝ hGd hZd, hDZ, fderiv_rot_apply, cross_rperp, ← hZy,
    inner_cross_right_self, zero_add] at hGZ
  rw [fderiv_inner_apply ℝ hGd hrd, fderiv_rperp_apply, inner_sub_right, inner_cross_right_self,
    real_inner_smul_right, hZy, inner_rot_axis, ← hZy, hsymm, hGZ]
  ring

/-- `Dκ(v) = 0` when `Df(v) = 0`, `Dx(v) = 0` and `Ds(v) = 0`. -/
theorem fderiv_kappa_eq_zero_of {Q : ℝ → ℝ} {y : E3} (hx0 : ‖rotationField o e y‖ ^ 2 ≠ 0)
    (hfd : DifferentiableAt ℝ (fun y => inner ℝ (cross (B y) (Z y)) (rperp o e y)) y)
    (hsd : DifferentiableAt ℝ s y) (hQd : DifferentiableAt ℝ Q (s y)) {v : E3}
    (h1 : fderiv ℝ (fun y => inner ℝ (cross (B y) (Z y)) (rperp o e y)) y v = 0)
    (h2 : fderiv ℝ (fun y => ‖rotationField o e y‖ ^ 2) y v = 0) (h3 : fderiv ℝ s y v = 0) :
    fderiv ℝ (kappa B Z s o e Q) y v = 0 := by
  have hQs : HasFDerivAt (fun y => Q (s y)) (deriv Q (s y) • fderiv ℝ s y) y :=
    hQd.hasDerivAt.comp_hasFDerivAt y hsd.hasFDerivAt
  have hxd : HasFDerivAt (fun y => ‖rotationField o e y‖ ^ 2)
      (fderiv ℝ (fun y => ‖rotationField o e y‖ ^ 2) y) y :=
    (differentiableAt_x o e y).hasFDerivAt
  have hinv := (hasFDerivAt_inv hx0).comp y hxd
  have hκ := ((hfd.hasFDerivAt.mul hinv).add ((hQs.mul hxd).mul_const ((2 : ℝ)⁻¹))).congr_of_eventuallyEq
    (f₁ := kappa B Z s o e Q) (Filter.Eventually.of_forall fun y' => by
      simp only [kappa, div_eq_mul_inv, Pi.add_apply, Pi.mul_apply, Function.comp_apply])
  rw [hκ.fderiv]
  simp [h1, h2, h3]

/-- **Rotation invariance** (M286 A.5, first half). For every `C²` profile `Q`, `D(Zκ) = 0` on
the join: on the known side `Z = R` and `Zκ = 0` (`fderiv_flux_Z_eq_zero`, `Zx = 0`, `Zs = 0`);
`D(Zκ)` is continuous, and the join is a limit of the known side along the family. -/
theorem kappa_rotation_jet (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3) (t₀ : ℝ)
    (hset : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hknown : MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e)
    (hρ : ∀ y ∈ leaf V s t₀, 0 < ‖rotationField o e y‖)
    (Q : ℝ → ℝ) (hQ : ContDiffAt ℝ 2 Q t₀) :
    ∀ y ∈ leaf V s t₀, fderiv ℝ (fun y => fderiv ℝ (kappa B Z s o e Q) y (Z y)) y = 0 := by
  intro y hy
  have hV : IsOpen V := hset.band.label.isOpen
  have hs : ContDiffOn ℝ ∞ s V := hset.band.label.smooth
  have hI : IsOpen I := hset.band.label.interval_open
  have he : ‖e‖ = 1 := hset.unit
  have hfam := hset.translation.family
  have hZs : ContDiffOn ℝ ∞ Z V := hset.translation.action.generator_smooth
  obtain ⟨hZt0, -⟩ := (FamilyTranslation.proof V B p s I hset.band X hfam M N
    hset.translation.coprime).2 Φ Z hset.translation
  have hZt : ∀ x ∈ V, fderiv ℝ s x (Z x) = 0 := fun x hx => (hZt0 x hx 0).2.1
  obtain ⟨u, rfl⟩ := chart_surj (hfam.chart t₀ hset.mem) hy
  set g := fun y => fderiv ℝ (kappa B Z s o e Q) y (Z y) with hg
  -- the known side `U₋ = V ∩ {s < t₀}`, where `Z = R`
  have hUo : IsOpen (V ∩ s ⁻¹' Iio t₀) := hs.continuousOn.isOpen_inter_preimage hV isOpen_Iio
  have hZR : ∀ y' ∈ V ∩ s ⁻¹' Iio t₀, Z y' = rotationField o e y' := fun y' hy' => by
    have hsI : s y' ∈ I := by rw [← hset.band.label.image_eq]; exact ⟨y', hy'.1, rfl⟩
    exact hknown (s y') ⟨hsI, hy'.2⟩ ⟨hy'.1, rfl⟩
  -- a neighbourhood of `y` where `κ` is differentiable
  have hev : ∀ᶠ y' in 𝓝 (X t₀ u), y' ∈ V ∧ ‖rotationField o e y'‖ ^ 2 ≠ 0 ∧
      DifferentiableAt ℝ Q (s y') := by
    have h1 : ∀ᶠ y' in 𝓝 (X t₀ u), y' ∈ V := hV.mem_nhds hy.1
    have h2 : ∀ᶠ y' in 𝓝 (X t₀ u), ‖rotationField o e y'‖ ^ 2 ≠ 0 :=
      (differentiableAt_x o e _).continuousAt.eventually_ne (by have := hρ _ hy; positivity)
    have h3 : ∀ᶠ y' in 𝓝 (X t₀ u), DifferentiableAt ℝ Q (s y') := by
      have hQe : ∀ᶠ t in 𝓝 (s (X t₀ u)), DifferentiableAt ℝ Q t := by
        rw [hy.2]
        exact (hQ.eventually (by simp)).mono fun t ht => ht.differentiableAt (by norm_num)
      exact (diffAt_of_smooth hV hs hy.1).continuousAt.tendsto.eventually hQe
    exact h1.and (h2.and h3)
  obtain ⟨O, hOP, hOo, hyO⟩ := eventually_nhds_iff.1 hev
  -- `Zκ = 0` on `O ∩ U₋`
  have hg0 : ∀ y' ∈ O ∩ (V ∩ s ⁻¹' Iio t₀), g y' = 0 := by
    intro y' hy'
    obtain ⟨hV', hx', hQd⟩ := hOP y' hy'.1
    have hZev : Z =ᶠ[𝓝 y'] rotationField o e := Filter.eventually_of_mem (hUo.mem_nhds hy'.2) hZR
    have hfd : DifferentiableAt ℝ (fun y => inner ℝ (cross (B y) (Z y)) (rperp o e y)) y' :=
      (contDiffOn_flux hset).differentiableOn (by simp) y' hV' |>.differentiableAt
        (hV.mem_nhds hV')
    have hx2 : fderiv ℝ (fun y => ‖rotationField o e y‖ ^ 2) y' (Z y') = 0 := by
      rw [fderiv_x_apply he, hZev.eq_of_nhds, inner_rperp_rot, mul_zero]
    exact fderiv_kappa_eq_zero_of hx' hfd (diffAt_of_smooth hV hs hV') hQd
      (fderiv_flux_Z_eq_zero hset hV' hZev) hx2 (hZt y' hV')
  have hdg0 : ∀ y' ∈ O ∩ (V ∩ s ⁻¹' Iio t₀), fderiv ℝ g y' = 0 := by
    intro y' hy'
    have h : g =ᶠ[𝓝 y'] fun _ => (0 : ℝ) :=
      Filter.eventually_of_mem ((hOo.inter hUo).mem_nhds hy') hg0
    rw [h.fderiv_eq, fderiv_const_apply]
  -- `D(Zκ)` is continuous at `y`
  have hκ2 := contDiffAt_kappa hset hQ hy (hρ _ hy)
  have hgC1 : ContDiffAt ℝ 1 g (X t₀ u) :=
    (hκ2.fderiv_right (m := 1) (by norm_num)).clm_apply
      ((hZs.contDiffAt (hV.mem_nhds hy.1)).of_le (by simp))
  have hgc : ContinuousAt (fderiv ℝ g) (X t₀ u) :=
    (hgC1.fderiv_right (m := 0) (by norm_num)).continuousAt
  -- the limit along `t ↦ X t u`, `t ↑ t₀`
  have hγ : ContinuousAt (fun t => X t u) t₀ :=
    ((hfam.smooth.comp (contDiffOn_id.prodMk contDiffOn_const)
      (fun t ht => ⟨ht, mem_univ _⟩)).continuousOn).continuousAt (hI.mem_nhds hset.mem)
  have hlim : Tendsto (fun t => fderiv ℝ g (X t u)) (𝓝[<] t₀) (𝓝 (fderiv ℝ g (X t₀ u))) :=
    (hgc.tendsto.comp hγ.tendsto).mono_left nhdsWithin_le_nhds
  have hev0 : ∀ᶠ t in 𝓝[<] t₀, fderiv ℝ g (X t u) = 0 := by
    have hO' : ∀ᶠ t in 𝓝 t₀, X t u ∈ O := hγ.preimage_mem_nhds (hOo.mem_nhds hyO)
    have hI' : ∀ᶠ t in 𝓝 t₀, t ∈ I := hI.mem_nhds hset.mem
    filter_upwards [nhdsWithin_le_nhds hO', nhdsWithin_le_nhds hI', self_mem_nhdsWithin]
      with t h1 h2 h3
    have hm := chart_mem (hfam.chart t h2) u
    exact hdg0 _ ⟨h1, hm.1, by simp only [mem_preimage, hm.2]; exact h3⟩
  exact tendsto_nhds_unique hlim (tendsto_const_nhds.congr' (hev0.mono fun t ht => ht.symm))

end QS.JoinShear
