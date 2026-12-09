module

public import QS.Defs.Pairs
public import QS.Defs.AxisData

@[expose] public section

namespace QS

open scoped ContDiff

/-- Witness for `QS.QZero` without the profile, `lean/statements/QZero.md`, Witnesses. There are a closed embedded
C¹ curve, a C^∞ pair along it, an arclength parametrization `σ` of the curve along `B` with `|B| = 1` on it,
defined on all of `ℝ`, and a parallel frame along it, such that `Q = 0` and `K = 1` at every `s`. -/
def QZero_witness_axis : Prop :=
  ∃ (γ : ℝ → E3) (L : ℝ) (N : Set E3) (B u : E3 → E3) (σ e₁ e₂ : ℝ → E3),
    IsClosedCurve γ L ∧ IsPair ∞ γ N B u ∧ IsAxisArc γ B σ Set.univ ∧ IsBishopFrameOn σ e₁ e₂ Set.univ ∧
      ∀ s : ℝ, quadrupole B σ e₁ e₂ s = 0 ∧ complexCurvature σ e₁ e₂ s = 1

end QS
