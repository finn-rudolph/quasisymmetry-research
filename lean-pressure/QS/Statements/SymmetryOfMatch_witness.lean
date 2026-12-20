module

public import QS.Defs.FamilyTranslation
public import QS.Defs.FillingExamples

@[expose] public section

namespace QS

open FillingExample

/-- B4.1c witness, statements/SymmetryOfMatch.md, resonant example of 41.
Agreement on a proper interior interval even with zero cross product everywhere. -/
def SymmetryOfMatch_witness : Prop :=
  ∀ p₀ : ℝ,
    let E := Set.Ioo (1 / 16 : ℝ) (3 / 16)
    IsRegularBand (U \ Γ) resonant (fun _ => p₀) s I ∧
    ∃ X : ℝ → ℝ × ℝ → E3,
      IsFamilyTranslation (U \ Γ) resonant s I X 1 0 (rotatePoint 0 north) (cross north) ∧
      ‖north‖ = 1 ∧ IsBandInterval I E ∧
      MatchesRotationOn (U \ Γ) s E (cross north) 0 north ∧
      ∀ x ∈ U \ Γ, cross (resonant x) (cross north x) = 0

end QS
