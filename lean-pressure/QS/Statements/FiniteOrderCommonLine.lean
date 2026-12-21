module

public import QS.Defs.FamilyTranslation
public import QS.Defs.RotationJets

@[expose] public section

namespace QS

/-- B4.4a, M280 proofs/B4.4 §§2–3, M181 §1 [f78b2eda].
The adjacent surfaces vary, the translation preserves strength on a collar
and its generator matches the rotation to all orders at the join. -/
def FiniteOrderCommonLine : Prop :=
  ∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3) (t₀ : ℝ),
    FrontierSetting V B p s I X M N Φ Z o e t₀ →
    MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e →
    HasFluxStrengthJet B X t₀ 0 ∧ (∃ n, ¬ HasFluxStrengthJet B X t₀ n) →
      ∃ δ : ℝ, 0 < δ ∧ Set.Ioo (t₀ - δ) (t₀ + δ) ⊆ I ∧
        (∀ t : ℝ, 0 < |t - t₀| → |t - t₀| < δ → ¬ HasConstantStrength (leaf V s t) B) ∧
        (∀ x ∈ V, |s x - t₀| < δ → ∀ v : ℝ, strengthSq B (Φ v x) = strengthSq B x) ∧
        MatchesRotationToAllOrders (leaf V s t₀) Z o e

end QS
