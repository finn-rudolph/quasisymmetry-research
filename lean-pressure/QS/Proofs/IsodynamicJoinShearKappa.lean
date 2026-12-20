module

public import QS.Defs.FamilyTranslation
public import QS.Proofs.IsodynamicJoinGeometryLocal
public import QS.Proofs.IsodynamicJoinShearFlux
import QS.Proofs.FamilyTranslation
import QS.Proofs.IsodynamicJoinGeometry
import QS.Proofs.IsodynamicJoinGeometryLeaf
import QS.Lib.Vector3
import Mathlib.Analysis.Calculus.FDeriv.Symmetric
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Comp
import Mathlib.Analysis.Calculus.FDeriv.CompCLM
import Mathlib.Analysis.Calculus.Deriv.Basic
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
* `kappa_rotation_jet` (**open**): `D(Zκ) = 0` on the join (rotation invariance on the known side,
  closure transfer; M286 A.5, first half).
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

/-- **Rotation invariance** (M286 A.5, first half): **open**. For every `C²` profile `Q`,
`D(Zκ) = 0` on the join. Source: on the known side `Z = R` and `s` is `R`-invariant, so `Zκ = 0`
there (`f/x = w(s) ⟨∇s, r⊥⟩ / x` and `x` are `R`-invariant); closure transfer (Cl). -/
theorem kappa_rotation_jet (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3) (t₀ : ℝ)
    (hset : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hknown : MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e)
    (hρ : ∀ y ∈ leaf V s t₀, 0 < ‖rotationField o e y‖)
    (Q : ℝ → ℝ) (hQ : ContDiffAt ℝ 2 Q t₀) :
    ∀ y ∈ leaf V s t₀, fderiv ℝ (fun y => fderiv ℝ (kappa B Z s o e Q) y (Z y)) y = 0 := sorry

/-! ### Regularity -/

theorem contDiff_rot' (o e : E3) : ContDiff ℝ ∞ (rotationField o e) := by
  rw [← contDiffOn_univ]
  exact contDiffOn_cross (X := fun _ : E3 => e) (Y := fun y : E3 => y - o) contDiffOn_const
    (contDiffOn_id.sub contDiffOn_const)

theorem contDiff_rperp (o e : E3) : ContDiff ℝ ∞ (rperp o e) := by
  have h1 : ContDiff ℝ ∞ (fun y : E3 => y - o) := contDiff_id.sub contDiff_const
  exact h1.sub ((h1.inner ℝ contDiff_const).smul contDiff_const)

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

end QS.JoinShear
