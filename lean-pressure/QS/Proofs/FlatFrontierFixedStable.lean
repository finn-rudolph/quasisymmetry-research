module

public import QS.Proofs.FlatFrontierFixedMatrix
import Mathlib.Topology.Instances.Matrix
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

/-! E2b, stable recovery of the first component from row 6 at three
points. Only the inverse at the two ends of the direction space is needed. -/

@[expose] public section

namespace QS.FlatFixed

open Set Filter Topology Meridian FlatCollar FrontierStrip FrontierRows
open scoped Matrix

def Recovers (M : Three) (C : ℝ) : Prop :=
  ∀ (v : RowV) (K : ℝ), (∀ i, ‖(M *ᵥ v) i‖ ≤ K) → ‖v 0‖ ≤ C * K

theorem Recovers.mono {M : Three} {C D : ℝ} (h : Recovers M C) (hcd : C ≤ D) :
    Recovers M D := fun v K hv =>
  (h v K hv).trans (mul_le_mul_of_nonneg_right hcd ((norm_nonneg _).trans (hv 0)))

theorem dot_bound {ι : Type} [Fintype ι] (u v : ι → ℂ) {K : ℝ}
    (h : ∀ i, ‖v i‖ ≤ K) :
    ‖u ⬝ᵥ v‖ ≤ (∑ i, ‖u i‖) * K := by
  rw [dotProduct,Finset.sum_mul]
  refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun i _ => ?_)
  rw [norm_mul]
  exact mul_le_mul_of_nonneg_left (h i) (norm_nonneg _)

theorem recovers_inv (M : Three) (hm : M.det ≠ 0) :
    Recovers M (∑ i, ‖M⁻¹ 0 i‖) := by
  intro v K hv
  have H := dot_bound (M⁻¹ 0) _ hv
  change ‖(M⁻¹ *ᵥ (M *ᵥ v)) 0‖ ≤ _ at H
  rwa [Matrix.mulVec_mulVec,Matrix.nonsing_inv_mul _ (isUnit_iff_ne_zero.mpr hm),
    Matrix.one_mulVec] at H

theorem recovers_open {M : Three} (hm : M.det ≠ 0) :
    ∃ C : ℝ, 0 < C ∧ ∀ᶠ N in 𝓝 M, Recovers N C := by
  let f (N : Three) := ∑ i, ‖N⁻¹ 0 i‖
  have hi := continuousAt_matrix_inv M (by rw [Ring.inverse_eq_inv']; exact continuousAt_inv₀ hm)
  have hc : ContinuousAt f M := by
    have hs : Continuous (fun N : Three => ∑ i, ‖N 0 i‖) :=
      continuous_finsetSum _ (fun i _ => (continuous_apply_apply 0 i).norm)
    exact hs.continuousAt.comp hi
  have hf : 0 ≤ f M := Finset.sum_nonneg fun _ _ => norm_nonneg _
  have hd : Continuous (fun N : Three => N.det) := continuous_id.matrix_det
  refine ⟨f M+1,by positivity,?_⟩
  filter_upwards [hd.continuousAt.eventually_ne hm,
    hc.eventually (gt_mem_nhds (lt_add_one (f M)))] with N hN h
  exact (recovers_inv N hN).mono (le_of_lt h)

namespace Shell

variable {d : FlatCollar} (s : Shell d) (hv : d.Valid)
    {ε₀ ε : ℝ} {G : E3 → E3} (hG : d.IsLevelMap ε₀ G)
    {k : ℤ × ℤ} (hk : d.IsComplement k) {θ γ : Plane → ℝ} (hθ : d.IsAngleLift ε₀ G k θ γ)
    {W : Model} (hw : FrontierRows.Valid W d ε₀ ε G k θ γ) (hl : W.lead = principal d θ γ)

include s hv hG hk hθ

theorem weight_ne {p : Plane} (hp : p ≠ 0) (he : p.2 = 0) (m) :
    weight d θ γ p m ≠ 0 := by
  have hx := center_reg hv m
  have ht := (strength_formula hv hx).symm.trans (s.strength m)
  have hη : 1 + d.frame.η (center d m) ≠ 0 :=
    right_ne_zero_of_mul (ht.trans_ne s.strength_pos.ne')
  have hc := s.slopeC_eq hv hG hk hθ p m
  have hn := hc.trans_ne (div_ne_zero (s.zeta_end hv hk hp he) (hv.regular.b_pos hx).ne')
  exact Complex.ofReal_ne_zero.mpr (mul_ne_zero (pow_ne_zero _ (neg_ne_zero.mpr hn))
    (div_ne_zero hη (mul_ne_zero two_ne_zero (hv.regular.ell_pos hx).ne')))

include hl

theorem raw_rank {F₁} (hr : StrengthRate d F₁) {p : Plane} (hp : p ≠ 0)
    (he : p.2 = 0) (t : ℂ) :
    ∃ a : Fin 3 → ℝ, (raw W θ γ a ((t,p),0)).det ≠ 0 := by
  obtain ⟨a,ha⟩ := s.end_rank hv hG hk hθ hr hp he
  refine ⟨a,?_⟩
  rw [raw_end hθ hG.width hl he,Matrix.det_mul,Matrix.det_diagonal]
  exact mul_ne_zero (Finset.prod_ne_zero_iff.mpr fun i _ =>
    s.weight_ne hv hG hk hθ hp he (a i)) ha

include hw

theorem recovery_end {F₁} (hr : StrengthRate d F₁) {p : Plane} (hp : p ≠ 0)
    (he : p.2 = 0) (hs : p ∈ square) {n : ℤ} (hn : n ≠ 0) :
    ∃ C : ℝ, 0 < C ∧ ∀ᶠ z : Plane × ℝ in 𝓝 (p,0),
      ∃ a, Recovers (raw W θ γ a ((freq n,z.1),z.2)) C := by
  obtain ⟨a,ha⟩ := s.raw_rank hv hG hk hθ hl hr hp he (freq n)
  obtain ⟨C,hC,H⟩ := recovers_open ha
  have hc : ContinuousAt (fun z : Plane × ℝ => raw W θ γ a ((freq n,z.1),z.2)) (p,0) :=
    (raw_smooth hw hθ a (p := (freq n,p)) ⟨freq_disk hn,hs⟩).comp
      (x := (p,0)) (g := raw W θ γ a) (f := fun z : Plane × ℝ => ((freq n,z.1),z.2)) (by fun_prop)
  refine ⟨C,hC,?_⟩
  filter_upwards [hc.eventually H] with z hz using ⟨a,hz⟩

end Shell
end QS.FlatFixed
