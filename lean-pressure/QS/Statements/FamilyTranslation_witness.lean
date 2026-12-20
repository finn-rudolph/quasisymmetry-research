module

public import QS.Defs.FamilyTranslation
public import QS.Defs.FillingExamples

@[expose] public section

namespace QS

open FillingExample

/-- B4.1a witness, statements/FamilyTranslation.md, the resonant band of 01.
The vertical rotation translates the second angle on every varying leaf. -/
def FamilyTranslation_witness : Prop :=
  ∀ p₀ : ℝ,
    IsRegularBand (U \ Γ) resonant (fun _ => p₀) s I ∧
    ∃ X : ℝ → ℝ × ℝ → E3,
      IsFamilyTranslation (U \ Γ) resonant s I X 1 0 (rotatePoint 0 north) (cross north) ∧
      ∀ t ∈ I, ∃ b : ℝ → ℝ, HasPrimitivePhase resonant (X t) 1 0 b

end QS
