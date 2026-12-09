module

public import QS.Defs.Pairs
public import QS.Defs.AxisData
public import QS.Defs.Profile

@[expose] public section

namespace QS

open scoped ContDiff ComplexConjugate

def Level2 : Prop :=
  ∀ (γ : ℝ → E3) (N : Set E3) (B u : E3 → E3), IsPair ∞ γ N B u →
    ∀ (σ : ℝ → E3) (a b : ℝ), IsAxisArc γ B σ (Set.Ioo a b) →
      ∀ e₁ e₂ : ℝ → E3, IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b) →
        ∀ (U : Set E3) (h w : ℝ × ℝ → ℝ), IsProfile B U h w → σ '' Set.Ioo a b ⊆ U →
          ∀ s ∈ Set.Ioo a b,
            HasDerivAt (complexCurvature σ e₁ e₂)
              (axisG B σ e₁ e₂ s - 2 * conj (complexCurvature σ e₁ e₂ s) * quadrupole B σ e₁ e₂ s) s ∧
            HasDerivAt (axisG B σ e₁ e₂)
              ((profileConstants h w).hF * complexCurvature σ e₁ e₂ s
                - 2 * conj (axisG B σ e₁ e₂ s) * quadrupole B σ e₁ e₂ s) s ∧
            4 * (conj (complexCurvature σ e₁ e₂ s) * axisG B σ e₁ e₂ s).im = fieldW B (σ s) ∧
            h ((1 : ℝ), (0 : ℝ)) = 0

end QS
