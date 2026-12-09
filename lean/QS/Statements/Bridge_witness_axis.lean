module

public import QS.Defs.Pairs
public import QS.Defs.AxisData

@[expose] public section

namespace QS

open scoped ContDiff

open TStar

/-- Witness for `QS.Bridge` and `QS.Level2` without the profile, `lean/statements/Bridge.md`, Witnesses.
There are a closed embedded C¹ curve, a C^∞ pair along it, an arclength parametrization `σ` of the curve along `B`
with `|B| = 1` on it, defined on all of `ℝ`, and a parallel frame along it, such that at every `s`: `K = 1`,
`Q = -i/2`, the frame quotient is `(t, c, d, a, u, v, η) = (1, -i/2, i/2, -i, 0, 0, 0)`, and an evaluation map at
this point of the chart exists. -/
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
