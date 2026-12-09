module

public import QS.Defs.Pairs
public import QS.Defs.AxisData
public import QS.Defs.Profile
public import QS.Defs.TStarSystem

@[expose] public section

namespace QS

open scoped ContDiff

open TStar

def Bridge : Prop :=
  ∀ (γ : ℝ → E3) (N : Set E3) (B u : E3 → E3), IsPair ∞ γ N B u →
    ∀ (σ : ℝ → E3) (a b : ℝ), IsAxisArc γ B σ (Set.Ioo a b) →
      ∀ e₁ e₂ : ℝ → E3, IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b) →
        ∀ (U : Set E3) (h w : ℝ × ℝ → ℝ), IsProfile B U h w → σ '' Set.Ioo a b ⊆ U →
          (∀ s ∈ Set.Ioo a b, quadrupole B σ e₁ e₂ s ≠ 0) →
            ∀ s ∈ Set.Ioo a b, ∀ φ : ChartRing →ₐ[ℂ] ℂ, IsChartPoint φ (frameQuotient B σ e₁ e₂ s) →
              (∀ i : Coord, HasDerivAt (fun r => frameQuotient B σ e₁ e₂ r i)
                (φ (D (profileConstants h w) (coord i))) s) ∧
              ∀ j : Fin 4, φ (row (profileConstants h w) j) = 0

end QS
