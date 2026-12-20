module

public import QS.Statements.FlatFrontier_witness
import QS.Proofs.JointBoozerChange
import Mathlib.Analysis.Calculus.IteratedDeriv.Lemmas

namespace QS

open Filter Topology JointBoozer

/-- Geometric input still required. The unit-strength shell of M186 [0eb11dc3]
restricted to a collar with nonzero pairing, with its rotation in joint angles. -/
private theorem unitStrengthCollar :
    ∃ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
      (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3),
      FrontierSetting V B p s I X M N Φ Z o e 0 ∧
      MatchesRotationOn V s (I ∩ Set.Iio 0) Z o e ∧
      ∀ x ∈ V, strengthSq B x = 1 ∧ angularPairing B Z x ≠ 0 := sorry

public theorem FlatFrontier_witness.below :
    ∃ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
      (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3),
      FrontierSetting V B p s I X M N Φ Z o e 0 ∧
      MatchesRotationOn V s (I ∩ Set.Iio 0) Z o e ∧
      (∀ x ∈ V, strengthSq B x = 1 ∧ angularPairing B Z x ≠ 0) ∧
      ∀ n, HasFluxStrengthJet B X 0 n := by
  obtain ⟨V, B, p, s, I, X, M, N, Φ, Z, o, e, h, below, unit⟩ := unitStrengthCollar
  refine ⟨V, B, p, s, I, X, M, N, Φ, Z, o, e, h, below, unit, ?_⟩
  intro n j _ u w
  apply Filter.EventuallyEq.iteratedDeriv_eq
  filter_upwards [h.band.label.interval_open.mem_nhds h.mem] with t ht
  have chart := h.translation.family.chart t ht
  exact (unit _ (chart_mem chart u).1).1.trans (unit _ (chart_mem chart w).1).1.symm

public theorem FlatFrontier_witness.proof : FlatFrontier_witness := by
  obtain ⟨V, B, p, s, I, X, M, N, Φ, Z, o, e, h, _, rest⟩ := FlatFrontier_witness.below
  exact ⟨V, B, p, s, I, X, M, N, Φ, Z, o, e, h, rest⟩

end QS
