module

public import QS.Proofs.FlatFrontierFixedRecover
public import QS.Proofs.FlatFrontierFixedSix
import QS.Proofs.FlatFrontierRowResidual
import Mathlib.Tactic.Ring

/-! E2b, the slope-weighted sigma estimate. When b_r² ψ ≤ 1 this
follows from the datum. Otherwise μ⁸ is large enough to pay for
the extra loss on Xu and both angular derivatives. -/

public section

namespace QS.FlatFixed

open Set Filter Topology Meridian FlatCollar FrontierStrip FrontierRows

variable {d : FlatCollar} (hv : d.Valid)
    {ε₀ ε : ℝ} {G : E3 → E3} (hG : d.IsLevelMap ε₀ G)
    {k : ℤ × ℤ} (hk : d.IsComplement k) {θ γ : Plane → ℝ} (hθ : d.IsAngleLift ε₀ G k θ γ)
    {W : Model} (hw : FrontierRows.Valid W d ε₀ ε G k θ γ)
    (hl : W.lead = principal d θ γ) {n : ℤ} (hn : n ≠ 0)
    {P : Budget} {δ : ℝ} (hp : Pays d δ P) (H : System ε₀ d.L P d.active (fields d G n))

include hv hw hn hp H

theorem raw_bound :
    ∃ C : ℝ, 0 < C ∧ ∀ᶠ ψ in 𝓝[>] (0:ℝ), ∀ K, loss (loss P) ψ K →
      ∀ J r, d.IsSlopeComponent ε₀ k J r → ψ ∈ J → ∀ m,
        ‖W.rows.B 6 r n (ψ,m) ⬝ᵥ d.obsV G r n (ψ,m)‖ ≤ C * K := by
  obtain ⟨A,hA,h⟩ := homogeneous_est hv hn H hw
  obtain ⟨B,hB,e,he,b⟩ := hw.residual_bound 0 hp.delta.1 (by linarith [hp.delta.2])
  refine ⟨B+A,add_pos hB hA,?_⟩
  filter_upwards [h,hp.floor,nonneg_of_est H.s.2.lose.lose,Ioc_mem_nhdsGT he.1,
    Ioc_mem_nhdsGT one_pos] with ψ hs hf hn' hψ ht
  intro K hK J r hJ hx m
  have hnK := hn' K hK
  have hu : d.F ψ ^ (2 - δ) ≤ K :=
    (hf (ψ*(ψ*K)) hK).trans ((mul_le_of_le_one_left (mul_nonneg hψ.1.le hnK)
      ht.2).trans (mul_le_of_le_one_left hnK ht.2))
  have hz := b ψ hψ J r hJ n hn (ψ,m) ⟨hx,hψ.1.le,le_rfl⟩ 6
  rw [pow_zero,one_mul] at hz
  have hl := hz.trans (mul_le_mul_of_nonneg_left hu hB.le)
  have he := (norm_sub_le _ _).trans (add_le_add hl (hs K hK m))
  rw [Model.res,add_sub_cancel_left,← add_mul] at he
  exact he

omit hv hw hp H in
theorem enough_scale (r : ℝ) {ψ : ℝ} (hψ : 0 < ψ) (hr : 1 ≤ slopeNorm r ^ 2 * ψ) :
    slopeNorm r ^ 2 ≤ ‖modeMu r n‖ ^ 8 * ψ := by
  have hb := slopeNorm_one_le r
  have ht : slopeNorm r ≤ ‖modeMu r n‖ := by
    rw [mu_norm]
    exact le_mul_of_one_le_right (slopeNorm_pos r).le (FrontierRows.one_le hn)
  have he : slopeNorm r ^ 4 ≤ ‖modeMu r n‖ ^ 8 :=
    (pow_le_pow_left₀ (slopeNorm_pos r).le ht _).trans
      (pow_le_pow_right₀ (hb.trans ht) (by decide : 4 ≤ 8))
  calc
    _ ≤ slopeNorm r ^ 2 * (slopeNorm r ^ 2 * ψ) := le_mul_of_one_le_right (sq_nonneg _) hr
    _ = slopeNorm r ^ 4 * ψ := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_right he hψ.le

include hG hk hθ hl

theorem weighted_sigma (hJ₁ : IsodynamicJoinGeometry) (hC : FlatFrontierEstimates)
    (hjet : ∀ i, HasFluxStrengthJet d.B d.X d.t₀ i) :
    ∃ C : ℝ, 0 < C ∧ ∀ᶠ ψ in 𝓝[>] (0:ℝ), ∀ K, loss P ψ K →
      ∀ J r, d.IsSlopeComponent ε₀ k J r → ψ ∈ J → ∀ m,
        slopeNorm r ^ 2 * ‖d.sigmaMode G n (ψ,m)‖ ≤ C * K := by
  obtain ⟨A,hA,hs⟩ := H.s.2
  obtain ⟨B,hB,hb⟩ := raw_bound hv hw hn hp H
  obtain ⟨C,hC,hc⟩ := recovery hJ₁ hC hv hjet hG hk hθ hw hl hn
  refine ⟨max A (C*B),hA.trans_le (le_max_left _ _),?_⟩
  filter_upwards [hs,hb,hc,nonneg_of_est H.s.2.lose,self_mem_nhdsWithin] with ψ hs hb hc hu hx
  intro K hK J r hJ hz m
  have hk' := hu K hK
  have hψ : 0 < ψ := hx
  rcases le_total (slopeNorm r ^ 2 * ψ) 1 with he|he
  · refine le_trans ?_ (mul_le_mul_of_nonneg_right (le_max_left _ _) hk')
    have ha := mul_le_mul_of_nonneg_left (hs (ψ*K) hK m) (sq_nonneg (slopeNorm r))
    apply ha.trans
    rw [show slopeNorm r ^ 2 * (A * (ψ*K)) = (slopeNorm r ^ 2 * ψ) * (A*K) by ring]
    exact mul_le_of_le_one_left (mul_nonneg hA.le hk') he
  · refine le_trans ?_ (mul_le_mul_of_nonneg_right (le_max_right _ _) hk')
    obtain ⟨a,ha⟩ := hc r he
    have hu' : loss (loss P) ψ (K / ψ) := by
      unfold loss
      rwa [mul_div_cancel₀ _ hψ.ne']
    have hv' := sigma_recover hv hG hk hθ hn hJ hz ha (hb _ hu' J r hJ hz) m
    apply (mul_le_mul_of_nonneg_right (enough_scale hn r hψ he) (norm_nonneg _)).trans
    rw [mul_right_comm]
    refine (mul_le_mul_of_nonneg_right hv' hψ.le).trans_eq ?_
    rw [mul_assoc,mul_assoc,div_mul_cancel₀ _ hψ.ne',mul_assoc]

end QS.FlatFixed
