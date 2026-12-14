module

public import QS.Defs.Filling

@[expose] public section

namespace QS

/-- [9bf982ee], X162/force_free and X164/audit §4 and REVIEW.
See `statements/ForceFreeProfile.md`. Any multiplier in curl B = μ B on the
solid is a smooth function of the prescribed regular label off the axis. -/
def ForceFreeProfile : Prop :=
  ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsAngularFilling U Γ B p s I → ForceFreeProfileOn U Γ B s I

end QS
