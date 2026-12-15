module

public import QS.Proofs.ZeroJoinEstimates
public import QS.Proofs.ZeroJoinFixedNormalize
import QS.Proofs.ZeroJoinShrink
import Mathlib.Topology.Order.LeftRightNhds
import Mathlib.Topology.MetricSpace.Thickening

/-! The fixed nonzero modes in companion 34. Inputs are shared with the high modes.
The normalized state uses w = Xa and U = A Xu. Its T equations are derived in
ZeroJoinFixedRows and ZeroJoinFixedCommute. ZeroJoinFixedPeriod proves the two
return conditions and ZeroJoinFixedNormalize gives the uniform little-o estimate. -/

public section

namespace QS

open Set Metric Filter Topology

namespace Meridian.Fixed.Family

variable (b : QS.Meridian.Fixed.Family)

private theorem coord {δ ε : ℝ} {x : E3} (h : ‖b.state 1 x‖ ≤ δ * b.F ε) (i : Fin 6) :
    ‖b.f.mode (b.y i) x b.n‖ ≤ δ * b.F ε := by
  simpa only [state, coeff, inv_one, one_smul] using
    (norm_le_pi_norm (b.state 1 x) i).trans h

private theorem mode_y {x : E3} (hx : x ∈ b.U) :
    b.f.mode (b.f.y b.v) x b.n = b.f.mode (b.f.a b.v) x b.n +
      (b.f.L x : ℂ) * b.f.mode (b.f.u b.v) x b.n := by
  have h := coeff_add (n := b.n) (M := 1) b.reg hx b.data.unknowns.a.smooth
    (b.reg.smooth_L.mul b.data.unknowns.u.smooth)
  rw [coeff_mul (b.reg.inv_L hx)] at h
  simp only [coeff, inv_one, one_smul] at h
  exact h

theorem cartesian (η : ℝ) (hη : 0 < η) :
    ∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, ∀ M : ℝ, (∀ z ∈ b.D ε, ∀ i, |b.v z i| ≤ M) →
      ∀ x ∈ b.D ε, ∀ i, ‖azimuthalMode b.f.o b.f.e b.v x i b.n‖ ≤ η * M := by
  obtain ⟨L,hL,hb⟩ := b.data.transfer
  obtain ⟨K,hK⟩ := b.data.slabs.compact.exists_bound_of_continuousOn
    (b.reg.smooth_L.continuousOn.mono b.data.slabs.inside)
  let w := η / L
  let δ := w / (1 + |K|)
  have hw : 0 < w := by unfold w; positivity
  have hδ : 0 < δ := by unfold δ; positivity
  have he : (1 + |K|) * δ = w := mul_div_cancel₀ _ (by positivity)
  have hl : δ ≤ w := by nlinarith [mul_nonneg (abs_nonneg K) hδ.le]
  obtain ⟨ε₀,hε₀,hh⟩ := mem_nhdsGT_iff_exists_Ioc_subset.mp (b.state_small δ hδ)
  refine ⟨ε₀,hε₀,fun ε hε M hM x hx i => ?_⟩
  have hs : ‖b.state 1 x‖ ≤ δ * b.F ε := hh hε x hx
  have hF : 0 ≤ b.F ε := b.data.estimates.rapid.nonneg _
  have hg := mul_le_mul_of_nonneg_right hl hF
  have hu : ‖b.f.mode (b.f.u b.v) x b.n‖ ≤ δ * b.F ε := b.coord hs 2
  have hd : ‖b.f.mode (b.f.d b.v) x b.n‖ ≤ δ * b.F ε := b.coord hs 1
  have ha : ‖b.f.mode (b.f.a b.v) x b.n‖ ≤ δ * b.F ε := b.coord hs 0
  have hy : ‖b.f.mode (b.f.y b.v) x b.n‖ ≤ w * b.F ε := by
    rw [b.mode_y (b.sub ε hx)]
    refine (norm_add_le _ _).trans ?_
    rw [norm_mul, Complex.norm_real]
    calc _ ≤ δ * b.F ε + |K| * (δ * b.F ε) :=
            add_le_add ha (mul_le_mul ((hK x (b.data.slabs.subset ε hx)).trans
              (le_abs_self K)) hu (norm_nonneg _) (abs_nonneg _))
      _ = (1+|K|) * δ * b.F ε := by ring
      _ = _ := by rw [he]
  have hv := hb ε M hM x hx b.n w hw.le hy (hd.trans hg) (hu.trans hg) i
  rwa [show L*w = η from mul_div_cancel₀ _ hL.ne'] at hv

end Meridian.Fixed.Family

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}

/-- Each fixed nonzero mode is uniformly o(F) on both sides of the join.
No assumption on nearby zeros of the pairing or on magnetic return times. -/
theorem zeroJoin_fixed_mode (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) {c : ℝ}
    (hc : ∀ x ∈ leaf V s t₀, Ψ x = c) :
    ∃ r₀ > 0, ∀ r ∈ Ioc 0 r₀, ∀ τ : ℝ, (τ = 1 ∨ τ = -1) → ∀ n : ℤ, n ≠ 0 →
      ∀ η > 0, ∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, ∀ M : ℝ,
        (∀ y ∈ joinSlab (leaf V s t₀) o e Ψ c r τ ε, ∀ i,
          |(K - rotationField o e) y i| ≤ M) →
        ∀ x ∈ joinSlab (leaf V s t₀) o e Ψ c r τ ε, ∀ i,
          ‖azimuthalMode o e (K - rotationField o e) x i n‖ ≤ η * M := by
  obtain ⟨α,U,hα,-,r₁,hr₁,hd⟩ := h.meridian_inputs hc
  obtain ⟨r₂,hr₂,-,hs⟩ := h.joinSlab_subset hc
  obtain ⟨r₃,hr₃,-,hl⟩ := h.orbitMean_level hc
  refine ⟨min r₁ (min r₂ r₃),by positivity,fun r hr τ hτ n hn => ?_⟩
  obtain ⟨h₁,h₂,h₃⟩ := (show r ≤ r₁ ∧ r ≤ r₂ ∧ r ≤ r₃ by
    simpa only [le_min_iff] using hr.2)
  let S := leaf V s t₀
  obtain ⟨δ,hδ,hsh⟩ := hs r ⟨hr.1,h₂⟩ τ hτ (interior (cthickening r S)) isOpen_interior
    ((self_subset_thickening hr.1 S).trans (thickening_subset_interior_cthickening _ _))
  let b : Meridian.Fixed.Family := {
    f := Meridian.reference o e Ψ α
    v := K - rotationField o e
    H := currentDefect B Φ
    B := B
    Ψ := Ψ
    S := S
    C := cthickening r S
    U := U
    D := joinSlab S o e Ψ c r τ
    c := c
    τ := τ
    n := n
    hn := hn
    side := hτ
    zero := hα
    data := hd r ⟨hr.1,h₁⟩ τ hτ
    slab := fun _ => rfl
    inv := fun _ _ hx => rotatePoint_mem_joinSlab h.unit h.leaf_rotates hx
    shrink := Filter.mem_of_superset (Ioc_mem_nhdsGT hδ) hsh
    base := fun z hz he => sub_eq_zero.mpr (eqOn_of_matchesRotationToAllOrders h.flat
      (hl z (cthickening_mono h₃ S hz) he)) }
  exact b.cartesian

end QS
