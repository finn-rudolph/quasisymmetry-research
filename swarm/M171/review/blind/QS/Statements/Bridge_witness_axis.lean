module

public import QS.Defs.Pairs
public import QS.Defs.AxisData

@[expose] public section

namespace QS

open scoped ContDiff

open TStar

def Bridge_witness_axis : Prop :=
  ∃ (γ : ℝ → E3) (L : ℝ) (N : Set E3) (B u : E3 → E3) (σ e₁ e₂ : ℝ → E3),
    IsClosedCurve γ L ∧ IsPair ∞ γ N B u ∧ IsAxisArc γ B σ Set.univ ∧ IsBishopFrameOn σ e₁ e₂ Set.univ ∧
      ∀ s : ℝ, complexCurvature σ e₁ e₂ s = 1 ∧ quadrupole B σ e₁ e₂ s = -Complex.I / 2 ∧
        frameQuotient B σ e₁ e₂ s Coord.t = 1 ∧ frameQuotient B σ e₁ e₂ s Coord.c = -Complex.I / 2 ∧
        frameQuotient B σ e₁ e₂ s Coord.d = Complex.I / 2 ∧ frameQuotient B σ e₁ e₂ s Coord.a = -Complex.I ∧
        frameQuotient B σ e₁ e₂ s Coord.u = 0 ∧ frameQuotient B σ e₁ e₂ s Coord.v = 0 ∧
        frameQuotient B σ e₁ e₂ s Coord.eta = 0 ∧
        ∃ φ : ChartRing →ₐ[ℂ] ℂ, IsChartPoint φ (frameQuotient B σ e₁ e₂ s)

end QS
