module

public import QS.Defs.Levels

@[expose] public section

namespace QS

/-- Witness (`lean/statements/GenuineRows.md`, Witnesses): the hypotheses of `GenuineRows` can be met together,
with level 5: there are a vacuum arc over a nonempty interval, a parallel frame along it with `K ≠ 0`, and functions
`h`, `w` that satisfy the profile relation to infinite order at `(1, 0)`, such that level 5 holds on the arc. -/
def GenuineRows_witness : Prop :=
  ∃ (N : Set E3) (B : E3 → E3) (σ : ℝ → E3) (a b : ℝ) (e₁ e₂ : ℝ → E3) (h w : ℝ × ℝ → ℝ),
    a < b ∧ IsVacuumArc N B σ (Set.Ioo a b) ∧ IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b) ∧
    IsFormalProfile h w ∧ (∀ s ∈ Set.Ioo a b, complexCurvature σ e₁ e₂ s ≠ 0) ∧
    IsLevel 5 B σ e₁ e₂ h w (Set.Ioo a b)

end QS
