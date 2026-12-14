module

public import QS.Proofs.ZeroMomentCore
import QS.Lib.FrenetCross
import QS.Proofs.AxialStrengthAxis
import QS.Proofs.AngularDefectCurrent
import QS.Proofs.ZeroMomentFields
import QS.Proofs.ZeroMomentFrenet
import QS.Proofs.ZeroMomentPhysics
import QS.Lib.Vector3
import Mathlib.Tactic.Module
import Mathlib.Analysis.Calculus.FDeriv.CompCLM
import Mathlib.Analysis.Calculus.FDeriv.Symmetric
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Topology.MetricSpace.HausdorffDistance

/-! Brackets with `B` on the core (lane M216, companion 09).

* `hasFDerivAt_zero_of_cubic`: a function bounded by `C‖y - x‖³` near `x` has zero derivative.
* `Setting.fderiv_transport_current`: `d(Bλ) = 0` on `Γ`, from the cubic estimate of 06.
* `fderiv_dir_comm`: `Y(Xf) - X(Yf) = [Y, X] f` with `[Y, X] = DX·Y - DY·X`.
* Frame vectors on the core: `V = kL`, `DB·L = -τN + xL`, `DB·N = kT - xN + (λ₀ - τ)L`, and
  `DV·B = k'L - kτN` along `η` (from `frame_core` and `∇F = 2 D_T T` on `Γ`).
* `binormal_transport`: `T(Vλ) = 0` on `Γ`, since `[B, V] = 0` there and `d(Bλ) = 0`. -/

public section

namespace QS.ZeroMoment

open scoped ContDiff Topology
open Set Filter

/-- A function bounded by `C‖y - x‖³` near `x` has zero derivative at `x`. -/
theorem hasFDerivAt_zero_of_cubic {f : E3 → ℝ} {x : E3} {W : Set E3} (hW : W ∈ 𝓝 x) {C : ℝ}
    (hC : 0 ≤ C) (hb : ∀ y ∈ W, |f y| ≤ C * ‖y - x‖ ^ 3) :
    HasFDerivAt f (0 : E3 →L[ℝ] ℝ) x := by
  have hfx : f x = 0 := by
    have := hb x (mem_of_mem_nhds hW)
    simp only [sub_self, norm_zero] at this
    norm_num at this
    exact this
  rw [hasFDerivAt_iff_isLittleO_nhds_zero, Asymptotics.isLittleO_iff]
  intro ε hε
  have hW' : {h : E3 | x + h ∈ W} ∈ 𝓝 (0 : E3) := by
    have hc : Continuous (fun h : E3 => x + h) := continuous_const.add continuous_id
    exact hc.continuousAt.preimage_mem_nhds (by simpa using hW)
  have hδ : 0 < min 1 (ε / (C + 1)) := lt_min one_pos (div_pos hε (by linarith))
  filter_upwards [hW', Metric.ball_mem_nhds (0 : E3) hδ] with h hh hball
  rw [mem_ball_zero_iff] at hball
  have h1 := hb _ hh
  simp only [add_sub_cancel_left] at h1
  simp only [hfx, sub_zero, ContinuousLinearMap.zero_apply, Real.norm_eq_abs]
  set n := ‖h‖ with hn_def
  have hn : 0 ≤ n := norm_nonneg h
  have hn1 : n ≤ 1 := (lt_of_lt_of_le hball (min_le_left _ _)).le
  have hn2 : n ≤ ε / (C + 1) := (lt_of_lt_of_le hball (min_le_right _ _)).le
  have hCn : C * n ≤ ε := by
    have h2 : (C + 1) * n ≤ ε := by
      rw [le_div_iff₀ (by linarith)] at hn2
      linarith
    nlinarith
  have hn3 : n ^ 3 ≤ n ^ 2 := pow_le_pow_of_le_one hn hn1 (by norm_num)
  have h3 : C * n ^ 3 ≤ ε * n := by
    have : C * n ^ 3 ≤ C * n ^ 2 := mul_le_mul_of_nonneg_left hn3 hC
    have h4 : C * n ^ 2 = (C * n) * n := by ring
    have h5 : (C * n) * n ≤ ε * n := mul_le_mul_of_nonneg_right hCn hn
    linarith
  linarith

/-- `Y(Xf) - X(Yf) = f'(DX·Y - DY·X)` for `C²` (here smooth) `f`. -/
theorem fderiv_dir_comm {f : E3 → ℝ} {X Y : E3 → E3} {x : E3} (hf : ContDiffAt ℝ ∞ f x)
    (hX : DifferentiableAt ℝ X x) (hY : DifferentiableAt ℝ Y x) :
    fderiv ℝ (fun z => fderiv ℝ f z (X z)) x (Y x) -
        fderiv ℝ (fun z => fderiv ℝ f z (Y z)) x (X x) =
      fderiv ℝ f x (fderiv ℝ X x (Y x) - fderiv ℝ Y x (X x)) := by
  have hdf : DifferentiableAt ℝ (fderiv ℝ f) x :=
    (hf.fderiv_right (m := 1) (by simp)).differentiableAt (by simp)
  rw [fderiv_clm_apply hdf hX, fderiv_clm_apply hdf hY]
  simp only [ContinuousLinearMap.add_apply, ContinuousLinearMap.coe_comp', Function.comp_apply,
    ContinuousLinearMap.flip_apply, map_sub]
  rw [hf.isSymmSndFDerivAt (by simp) (Y x) (X x)]
  ring

variable {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {A₀ Ψ₀ σ : ℝ}

namespace Setting

variable (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ)
include H

/-- `d(Bλ) = 0` on the core. -/
theorem fderiv_transport_current {x : E3} (hx : x ∈ Γ) :
    fderiv ℝ (magneticDerivative B (parallelCurrentCoeff B)) x = 0 := by
  have hest := H.zeroRank.estimates
  dsimp only at hest
  obtain ⟨W, hWo, hΓW, -, C, hC, hb⟩ := hest
  refine (hasFDerivAt_zero_of_cubic (hWo.mem_nhds (hΓW hx)) hC.le (fun y hy => ?_)).fderiv
  have h := (hb y hy).2
  have hd : Metric.infDist y Γ ≤ ‖y - x‖ := by
    rw [← dist_eq_norm]
    exact Metric.infDist_le_dist_of_mem hx
  have h0 : 0 ≤ Metric.infDist y Γ := Metric.infDist_nonneg
  have hp : Metric.infDist y Γ ^ 3 ≤ ‖y - x‖ ^ 3 := pow_le_pow_left₀ h0 hd 3
  have hp' := mul_le_mul_of_nonneg_left hp hC.le
  have h1 := norm_nonneg (fderiv ℝ Ψ y)
  have h2 := norm_nonneg (fderiv ℝ p y)
  have h3 := norm_nonneg (fderiv ℝ (angularPairing B K) y)
  have h4 := abs_nonneg (magneticDerivative B (strengthSq B) y)
  have h6 := norm_nonneg (boozerField B y - (angularPairing B K y)⁻¹ • K y)
  linarith

/-- `⟨B, DB·v⟩ = ⟨D_T T, v⟩` on the unit-strength core. -/
theorem inner_field_fderiv {x : E3} (hx : x ∈ Γ) (v : E3) :
    inner ℝ (B x) (fderiv ℝ B x v) = inner ℝ (fieldCurvature B x) v := by
  have hd := H.equilibrium.differentiableAt_field (H.subset hx)
  have h1 := Axial.fderiv_strengthSq_apply hd v
  have h3 := fderiv_eq_inner_gradient (strengthSq B) x v
  rw [H.core.axial.gradient_eq x hx, real_inner_smul_left] at h3
  linarith

end Setting

section Frame

variable (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ) {η : ℝ → E3} {P : ℝ}
  (hη : IsAxisParam Γ B η P)
include H hη

theorem tangent_eq_field (l : ℝ) : deriv η l = B (η l) := hη.velocity l

theorem fieldCurvature_eq_normal (l : ℝ) :
    fieldCurvature B (η l) = Frenet.curvature η l • Frenet.normal η l := by
  rw [← hη.deriv_deriv H.equilibrium H.subset H.unit, Frenet3.deriv_deriv_eq (H.curvature_pos hη)]

/-- `V = kL` on the core. -/
theorem V_eq (l : ℝ) :
    Moments.V B (η l) = Frenet.curvature η l • Frenet.binormal η l := by
  unfold Moments.V
  rw [IsAxisParam.fieldTangent_eq H.unit (hη.mem l), fieldCurvature_eq_normal H hη,
    cross_smul_right', ← hη.velocity l]
  rfl

theorem inner_tangent_fderiv (l : ℝ) (v : E3) :
    inner ℝ (deriv η l) (fderiv ℝ B (η l) v) =
      Frenet.curvature η l * inner ℝ (Frenet.normal η l) v := by
  rw [hη.velocity, H.inner_field_fderiv (hη.mem l), fieldCurvature_eq_normal H hη,
    real_inner_smul_left]

variable {lam : ℝ} (hlam : ∀ x ∈ Γ, parallelCurrentCoeff B x = lam)
include hlam

/-- `DB·L = -τN + xL` on the core. -/
theorem fderiv_field_binormal (l : ℝ) :
    fderiv ℝ B (η l) (Frenet.binormal η l) =
      (-Frenet.torsion η l) • Frenet.normal η l + xf η l • Frenet.binormal η l := by
  have hs := H.contDiff_param hη
  have hu := hη.norm_deriv H.unit
  have hk := H.curvature_pos hη
  obtain ⟨-, -, f3, f4⟩ := frame_core H hη hlam l
  have hdec := eq_frame_sum (hu l) (Frenet3.norm_normal hk l)
    (Frenet3.inner_tangent_normal hs hu hk l) (fderiv ℝ B (η l) (Frenet.binormal η l))
  have hT : inner ℝ (fderiv ℝ B (η l) (Frenet.binormal η l)) (deriv η l) = 0 := by
    rw [real_inner_comm, inner_tangent_fderiv H hη, Frenet3.inner_normal_binormal, mul_zero]
  rw [hT, zero_smul, zero_add, f3, ← Frenet3.binormal_eq, f4] at hdec
  exact hdec

/-- `DB·N = kT - xN + (λ₀ - τ)L` on the core. -/
theorem fderiv_field_normal (l : ℝ) :
    fderiv ℝ B (η l) (Frenet.normal η l) =
      Frenet.curvature η l • deriv η l + (-xf η l) • Frenet.normal η l +
        (lam - Frenet.torsion η l) • Frenet.binormal η l := by
  have hs := H.contDiff_param hη
  have hu := hη.norm_deriv H.unit
  have hk := H.curvature_pos hη
  obtain ⟨f1, f2, -, -⟩ := frame_core H hη hlam l
  have hdec := eq_frame_sum (hu l) (Frenet3.norm_normal hk l)
    (Frenet3.inner_tangent_normal hs hu hk l) (fderiv ℝ B (η l) (Frenet.normal η l))
  have hT : inner ℝ (fderiv ℝ B (η l) (Frenet.normal η l)) (deriv η l) =
      Frenet.curvature η l := by
    have hNN : inner ℝ (Frenet.normal η l) (Frenet.normal η l) = 1 := by
      rw [real_inner_self_eq_norm_sq, Frenet3.norm_normal hk l, one_pow]
    rw [real_inner_comm, inner_tangent_fderiv H hη, hNN, mul_one]
  rw [hT, f1, ← Frenet3.binormal_eq, f2] at hdec
  exact hdec

/-- `DV·B = k'L - kτN` along the core. -/
theorem fderiv_V_field (l : ℝ) :
    fderiv ℝ (Moments.V B) (η l) (B (η l)) =
      deriv (Frenet.curvature η) l • Frenet.binormal η l +
        Frenet.curvature η l • ((-Frenet.torsion η l) • Frenet.normal η l) := by
  have hs := H.contDiff_param hη
  have hu := hη.norm_deriv H.unit
  have hk := H.curvature_pos hη
  have hV : DifferentiableAt ℝ (Moments.V B) (η l) :=
    H.differentiableAt_of_on (contDiffOn_V H.equilibrium) (hη.mem l)
  have h1 := hV.hasFDerivAt.comp_hasDerivAt l (hη.hasDerivAt l)
  have hkd : HasDerivAt (Frenet.curvature η) (deriv (Frenet.curvature η) l) l :=
    ((contDiff_curvature hs hk).differentiable (by simp) l).hasDerivAt
  have h2 := hkd.smul (Frenet3.hasDerivAt_binormal hs hu hk l)
  have heq : (Moments.V B ∘ η) = fun t => Frenet.curvature η t • Frenet.binormal η t :=
    funext fun t => V_eq H hη t
  rw [heq] at h1
  rw [h1.unique h2, add_comm]

/-- `T(Vλ) = 0` on the core: `[B, V] = 0` there and `d(Bλ) = 0`. -/
theorem binormal_transport_param (l : ℝ) :
    fderiv ℝ (Moments.Vlambda B) (η l) (B (η l)) = 0 := by
  have hE := H.equilibrium
  have hx := hη.mem l
  have hlamd : ContDiffAt ℝ ∞ (parallelCurrentCoeff B) (η l) :=
    hE.contDiffOn_parallelCurrentCoeff.contDiffAt (hE.isOpen.mem_nhds (H.subset hx))
  have hc := fderiv_dir_comm hlamd (H.differentiableAt_of_on (contDiffOn_V hE) hx)
    (H.differentiableAt_of_on hE.field_smooth hx)
  have hB : fderiv ℝ (fun z => fderiv ℝ (parallelCurrentCoeff B) z (B z)) (η l) = 0 :=
    H.fderiv_transport_current hx
  have hbr : fderiv ℝ (Moments.V B) (η l) (B (η l)) - fderiv ℝ B (η l) (Moments.V B (η l)) =
      0 := by
    have hk := H.curvature_pos hη
    rw [fderiv_V_field H hη hlam, V_eq H hη, map_smul, fderiv_field_binormal H hη hlam]
    simp only [xf, smul_add, smul_smul]
    rw [mul_div_cancel₀ _ (hk l).ne']
    module
  rw [hB, hbr, map_zero] at hc
  show fderiv ℝ (fun z => fderiv ℝ (parallelCurrentCoeff B) z (Moments.V B z)) (η l) (B (η l)) = 0
  simpa using hc

end Frame

/-- `T(Vλ) = 0` on the core. -/
theorem binormal_transport (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ) :
    ∀ x ∈ Γ, fderiv ℝ (Moments.Vlambda B) x (B x) = 0 := by
  obtain ⟨η, P, hη⟩ := H.exists_param
  obtain ⟨lam, hlam⟩ := H.exists_current
  intro x hx
  rw [← hη.range] at hx
  obtain ⟨l, rfl⟩ := hx
  exact binormal_transport_param H hη hlam l

end QS.ZeroMoment
