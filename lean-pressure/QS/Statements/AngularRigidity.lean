module

public import QS.Defs.Rotation

@[expose] public section

namespace QS

/-- [9bf982ee], X162/proof and REVIEW 1–13, X164/audit and REVIEW. See
`statements/AngularRigidity.md`. The axis is a circle and every rotation about its
normal line through the center preserves the field and each given torus. -/
def AngularRigidity : Prop :=
  ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsAngularFilling U Γ B p s I →
      ∃ (o e : E3) (r : ℝ), IsAxisCircle Γ o e r ∧ IsRotationSymmetry U Γ B s I o e

end QS
