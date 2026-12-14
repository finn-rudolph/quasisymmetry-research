module

public import QS.Defs.Marking
public import QS.Defs.Rotation

@[expose] public section

namespace QS

/-- [9bf982ee, 5a3f3149], X162/geometry sections 1 and 5, REVIEW 13.
See `statements/PreferredHelicity.md`. For every circle and rotation supplied by
41, each leaf admits the preferred marking and every primitive phase agrees
with linking up to sign, giving helicity ±(1,0) in that marking. -/
def PreferredHelicity : Prop :=
  ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsAngularFilling U Γ B p s I →
      ∀ (o e : E3) (r : ℝ), IsAxisCircle Γ o e r → IsRotationSymmetry U Γ B s I o e →
        ∀ t ∈ I, HasPreferredHelicity (leaf (U \ Γ) s t) B s o e r

end QS
