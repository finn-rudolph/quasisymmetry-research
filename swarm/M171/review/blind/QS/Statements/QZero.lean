module

public import QS.Defs.Pairs
public import QS.Defs.AxisData
public import QS.Defs.Profile

@[expose] public section

namespace QS

open scoped ContDiff

open TStar

def QZero : Prop :=
  ∀ (γ : ℝ → E3) (N : Set E3) (B u : E3 → E3), IsPair ∞ γ N B u →
    ∀ (σ : ℝ → E3) (a b : ℝ), IsAxisArc γ B σ (Set.Ioo a b) →
      ∀ e₁ e₂ : ℝ → E3, IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b) →
        ∀ (U : Set E3) (h w : ℝ × ℝ → ℝ), IsProfile B U h w → σ '' Set.Ioo a b ⊆ U →
          (∀ s ∈ Set.Ioo a b, quadrupole B σ e₁ e₂ s = 0) →
            ∀ s ∈ Set.Ioo a b, ∀ s' ∈ Set.Ioo a b,
              frameQuotient B σ e₁ e₂ s Coord.t = frameQuotient B σ e₁ e₂ s' Coord.t ∧
              frameQuotient B σ e₁ e₂ s Coord.a = frameQuotient B σ e₁ e₂ s' Coord.a

end QS
