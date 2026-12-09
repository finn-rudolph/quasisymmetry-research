module

public import QS.Defs.Levels

@[expose] public section

namespace QS

open scoped ContDiff

/-- Witness (`lean/statements/GenuineRows.md`, Witnesses): the hypotheses of `GenuineRows` other than the profile
relation can be met, with every level: there are a vacuum arc over a nonempty interval, a parallel frame along it
with `K ≠ 0`, and functions `h`, `w`, `C^∞` at `(1, 0)` with `w(1, 0) ≠ 0`, such that level `n` holds on the arc for
every `n`. -/
def GenuineRows_witness_levels : Prop :=
  ∃ (N : Set E3) (B : E3 → E3) (σ : ℝ → E3) (a b : ℝ) (e₁ e₂ : ℝ → E3) (h w : ℝ × ℝ → ℝ),
    a < b ∧ IsVacuumArc N B σ (Set.Ioo a b) ∧ IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b) ∧
    ContDiffAt ℝ ∞ h ((1 : ℝ), (0 : ℝ)) ∧ ContDiffAt ℝ ∞ w ((1 : ℝ), (0 : ℝ)) ∧ w ((1 : ℝ), (0 : ℝ)) ≠ 0 ∧
    (∀ s ∈ Set.Ioo a b, complexCurvature σ e₁ e₂ s ≠ 0) ∧
    ∀ n : ℕ, IsLevel n B σ e₁ e₂ h w (Set.Ioo a b)

end QS
