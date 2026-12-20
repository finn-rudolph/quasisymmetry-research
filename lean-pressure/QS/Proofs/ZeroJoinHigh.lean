module

public import QS.Proofs.ZeroJoinEstimates
import QS.Proofs.ZeroJoinHighGeometry
import Mathlib.Topology.MetricSpace.Thickening

/-! # High angular modes at the zero-pairing join

This proof uses the eight scaled variables of X155/determinant (17).
It works directly along a hypothetical sequence of failures. Thus we
need neither the full angular polynomial nor a bound on its degree.

* `Uniform.power` chooses one cutoff and one positive relative power of
  the amplitude. Failure produces modes tending to infinity at points
  tending to the join. `Sample.tail` uses three angular derivatives to
  reduce to frequencies growing more slowly than every inverse power.
* `Sample.vanishing` realizes the rows in a differential quotient.
  A coefficient with a nonzero limiting mixed derivative cancels even
  at a zero of its limiting value (`Directions.nonflat`).
* `Rows.vanish` first uses the fast row to control the unscaled transport
  on the span of the state, then uses the slow observation on that span.
  Finite generation gives vanishing in the quotient.
* `Join.tests` supplies the required derivatives everywhere on the join.
  See `ZeroJoinHighBasic` for the pivots, `ZeroJoinHighFirst` for the
  fast factor, and `ZeroJoinHighSecond` for the slow factor.
-/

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
  have horb : ∃ (X : ℝ × ℝ → E3) (M N : ℤ) (ε : ℝ),
      IsJointChart (leaf V s t₀) B s X ∧ HasAngularOrbit Φ K X M N ε := by
    obtain ⟨X, M, N, bb, hrep⟩ := h.leaves t₀ h.mem
    obtain ⟨ε, -, horb⟩ := h.action.orbit t₀ h.mem X M N bb hrep
    exact ⟨X, M, N, ε, hrep.1, horb⟩
  let b : Meridian.High.Join := ⟨V,B,p,s,I,Φ,K,Ψ,A,a,o,e,t₀,c,α,U,h.toJoinSetting,horb,hc,hα,ha,
    hu,fun x hx i => ⟨(H.jets x hx i).1,(H.jets x hx i).2.1⟩⟩
  have Z : Meridian.High.Uniform (Meridian.reference o e Ψ α) (leaf V s t₀)
      (cthickening r (leaf V s t₀)) U (joinSlab (leaf V s t₀) o e Ψ c r τ)
      (K - rotationField o e) B Ψ (currentDefect B Φ) := ⟨H,
    fun _ _ hx => rotatePoint_mem_joinSlab h.unit h.leaf_rotates hx,
    fun x hx => h.divergence_departure x (ha.subset hx),b.compact,hu,
    fun _ hx => Meridian.High.Join.tests (b := b) hx h.leaves⟩
  exact Z.cartesian

end QS
