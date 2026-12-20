module

public import QS.Defs.FamilyTranslation

@[expose] public section

namespace QS

/-- B4.1b, M280 split §3 and proofs/B4.1, X186 §1 [cb833b77].
A rotation preserving the field and the leaves acts by one primitive
translation throughout the chosen joint family. -/
def RotationIsTranslation : Prop :=
  ∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsRegularBand V B p s I →
    ∀ X : ℝ → ℝ × ℝ → E3, IsJointFamily V B s I X →
    ∀ o e : E3, ‖e‖ = 1 → IsRotationSymmetry V ∅ B s I o e →
      ∃ M N : ℤ, IsFamilyTranslation V B s I X M N (rotatePoint o e) (rotationField o e)

end QS
