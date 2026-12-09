module

import QS.Proofs.Endgame_of_inputs
import QS.Statements.NOfInputsOfTopInputs

/-! Negative control for `compose.lean`: the same check must fail for a body that differs in one symbol
(`< 0` replaced by `≤ 0`). Expected: one error. -/

open scoped ContDiff in
def topVariant : Prop :=
  ∀ (γ : ℝ → QS.E3) (L : ℝ), QS.IsClosedCurve γ L →
    ∀ (N : Set QS.E3) (B u : QS.E3 → QS.E3), QS.IsPair ∞ γ N B u → ∀ t₀ : ℝ, QS.IsEllipticAt γ B u t₀ →
      ∃ (N' : Set QS.E3) (B' u' : QS.E3 → QS.E3) (σ e₁ e₂ : ℝ → QS.E3),
        QS.IsPair ∞ γ N' B' u' ∧ QS.IsAxisArc γ B' σ Set.univ ∧ QS.IsBishopFrameOn σ e₁ e₂ Set.univ ∧
        (∀ s₀ : ℝ, ∃ (a b : ℝ) (U : Set QS.E3) (h w : ℝ × ℝ → ℝ),
          s₀ ∈ Set.Ioo a b ∧ QS.IsProfile B' U h w ∧ σ '' Set.Ioo a b ⊆ U) ∧
        ∃ (a b : ℝ) (U : Set QS.E3) (h w : ℝ × ℝ → ℝ),
          (Set.Ioo a b).Nonempty ∧ QS.IsProfile B' U h w ∧ σ '' Set.Ioo a b ⊆ U ∧ QS.partialFG h 1 0 (1, 0) ≤ 0

example : (type_of% @QS.N_of_inputs_of_flowBox) = (topVariant → QS.NOfInputs) := by
  delta topVariant
  with_reducible rfl
