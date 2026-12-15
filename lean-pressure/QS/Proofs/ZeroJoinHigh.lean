module

public import QS.Proofs.ZeroJoinEstimates
import QS.Proofs.ZeroJoinHighGeometry
import Mathlib.Topology.MetricSpace.Thickening

public section

namespace QS

open Set Metric

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}

/-- High modes, companion 34, X155/continuation §4 (11). The cutoff
precedes the tolerance. Uniform.power proves a positive power gain by
ruling out a sequence of failures in the differential quotient. Its
finite derivative hypotheses on the reference are isolated in Join.tests. -/
theorem zeroJoin_high_modes (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) {c : ℝ}
    (hc : ∀ x ∈ leaf V s t₀, Ψ x = c) :
    ∃ r₀ > 0, ∀ r ∈ Ioc 0 r₀, ∀ τ : ℝ, (τ = 1 ∨ τ = -1) → ∃ n₀ : ℕ,
      ∀ η > 0, ∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, ∀ M : ℝ,
        (∀ y ∈ joinSlab (leaf V s t₀) o e Ψ c r τ ε, ∀ i,
          |(K - rotationField o e) y i| ≤ M) →
        ∀ x ∈ joinSlab (leaf V s t₀) o e Ψ c r τ ε, ∀ i, ∀ n : ℤ, n ≠ 0 → (n₀ : ℤ) ≤ |n| →
          ‖azimuthalMode o e (K - rotationField o e) x i n‖ ≤ η * M / (n : ℝ) ^ 2 := by
  obtain ⟨α,U,hα,ha,r₀,hr₀,hd⟩ := h.meridian_inputs hc
  refine ⟨r₀,hr₀,fun r hr τ hτ => ?_⟩
  have H := hd r hr τ hτ
  have hu : leaf V s t₀ ⊆ U := (self_subset_cthickening (δ := r) _).trans H.slabs.inside
  let b : Meridian.High.Join := ⟨V,B,p,s,I,Φ,K,Ψ,A,a,o,e,t₀,c,α,U,h,hc,hα,ha,hu,
    fun x hx i => ⟨(H.jets x hx i).1,(H.jets x hx i).2.1⟩⟩
  have Z : Meridian.High.Uniform (Meridian.reference o e Ψ α) (leaf V s t₀)
      (cthickening r (leaf V s t₀)) U (joinSlab (leaf V s t₀) o e Ψ c r τ)
      (K - rotationField o e) B Ψ (currentDefect B Φ) := ⟨H,
    fun _ _ hx => rotatePoint_mem_joinSlab h.unit h.leaf_rotates hx,
    fun x hx => h.divergence_departure x (ha.subset hx),b.compact,hu,
    fun _ hx => Meridian.High.Join.tests (b := b) hx⟩
  exact Z.cartesian

end QS
