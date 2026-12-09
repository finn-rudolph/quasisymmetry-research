module

public import QS.Defs.Pairs
public import QS.Defs.AxisData
public import QS.Defs.Profile

@[expose] public section

namespace QS

open scoped ContDiff

/-- Witness for `QS.QZero`, `lean/statements/QZero.md`, Witnesses: its hypotheses can be met. There are a C^∞ pair
along a curve, an arc over a nonempty interval with `|B| = 1` on it, a parallel frame along the arc and a profile
around it, such that `Q = 0` at every point of the arc. -/
def QZero_witness : Prop :=
  ∃ (γ : ℝ → E3) (N : Set E3) (B u : E3 → E3) (σ : ℝ → E3) (a b : ℝ) (e₁ e₂ : ℝ → E3)
    (U : Set E3) (h w : ℝ × ℝ → ℝ),
    IsPair ∞ γ N B u ∧ a < b ∧ IsAxisArc γ B σ (Set.Ioo a b) ∧
      IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b) ∧ IsProfile B U h w ∧ σ '' Set.Ioo a b ⊆ U ∧
      ∀ s ∈ Set.Ioo a b, quadrupole B σ e₁ e₂ s = 0

end QS
