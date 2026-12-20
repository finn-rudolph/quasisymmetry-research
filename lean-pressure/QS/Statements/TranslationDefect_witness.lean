module

public import QS.Defs.FamilyTranslation
public import QS.Defs.FillingExamples

@[expose] public section

namespace QS

open FillingExample

/-- B4.1d witness, statements/TranslationDefect.md, resonant example of 01.
Translation of the first angle gives nonzero σ somewhere on every leaf. -/
def TranslationDefect_witness : Prop :=
  ∀ p₀ : ℝ,
    IsRegularBand (U \ Γ) resonant (fun _ => p₀) s I ∧
    ∃ (X : ℝ → ℝ × ℝ → E3) (Φ : ℝ → E3 → E3) (Z : E3 → E3),
      IsFamilyTranslation (U \ Γ) resonant s I X 0 1 Φ Z ∧
      ∀ t ∈ I, ∃ x ∈ leaf (U \ Γ) s t, translationSigma resonant Z x ≠ 0

end QS
