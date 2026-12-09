module

public import QS.Defs.Pairs
public import QS.Defs.AxisData
public import QS.Defs.Profile

@[expose] public section

namespace QS

open scoped ContDiff

/-- Witness for `QS.Level2`, `lean/statements/Level2.md`, Witnesses: the hypotheses of Level 2 can be met, along a
closed curve. There are a closed embedded C¹ curve, a C^∞ pair along it, an arc over a nonempty interval with
`|B| = 1` on it, a parallel frame along the arc and a profile around it. -/
def Level2_witness : Prop :=
  ∃ (γ : ℝ → E3) (L : ℝ) (N : Set E3) (B u : E3 → E3) (σ : ℝ → E3) (a b : ℝ) (e₁ e₂ : ℝ → E3)
    (U : Set E3) (h w : ℝ × ℝ → ℝ),
    IsClosedCurve γ L ∧ IsPair ∞ γ N B u ∧ a < b ∧ IsAxisArc γ B σ (Set.Ioo a b) ∧
      IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b) ∧ IsProfile B U h w ∧ σ '' Set.Ioo a b ⊆ U

end QS
