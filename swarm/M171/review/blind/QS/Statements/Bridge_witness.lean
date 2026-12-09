module

public import QS.Defs.Pairs
public import QS.Defs.AxisData
public import QS.Defs.Profile

@[expose] public section

namespace QS

open scoped ContDiff

open TStar

def Bridge_witness : Prop :=
  ∃ (γ : ℝ → E3) (L : ℝ) (N : Set E3) (B u : E3 → E3) (σ : ℝ → E3) (a b : ℝ) (e₁ e₂ : ℝ → E3)
    (U : Set E3) (h w : ℝ × ℝ → ℝ),
    IsClosedCurve γ L ∧ IsPair ∞ γ N B u ∧ a < b ∧ IsAxisArc γ B σ (Set.Ioo a b) ∧
      IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b) ∧ IsProfile B U h w ∧ σ '' Set.Ioo a b ⊆ U ∧
      ∀ s ∈ Set.Ioo a b, quadrupole B σ e₁ e₂ s ≠ 0 ∧
        ∃ φ : ChartRing →ₐ[ℂ] ℂ, IsChartPoint φ (frameQuotient B σ e₁ e₂ s)

end QS
