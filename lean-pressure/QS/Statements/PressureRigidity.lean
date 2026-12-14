module

public import QS.Defs.Marking
public import QS.Defs.Rotation

@[expose] public section

namespace QS

/-- [9bf982ee], X162/proof, geometry and force_free, X164/audit and their reviews.
See `statements/PressureRigidity.md`. One rotation group preserves the entire
angular filling, the preferred helicity is ±(1,0), and any force-free multiplier
has a smooth profile on the regular interval. -/
def PressureRigidity : Prop :=
  ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsAngularFilling U Γ B p s I →
      ∃ (o e : E3) (r : ℝ),
        IsAxisCircle Γ o e r ∧
        IsRotationSymmetry U Γ B s I o e ∧
        (∀ t ∈ I, HasPreferredHelicity (leaf (U \ Γ) s t) B s o e r) ∧
        ForceFreeProfileOn U Γ B s I

end QS
