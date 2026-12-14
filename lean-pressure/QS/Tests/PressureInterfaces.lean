module

import QS.Statements.AngularRigidity
import QS.Statements.PreferredHelicity
import QS.Statements.ForceFreeProfile
import QS.Statements.PressureRigidity

/-! Check that the public statements compose with the same data and no other premises. -/

namespace QS

example (rotation : AngularRigidity) (helicity : PreferredHelicity)
    (profile : ForceFreeProfile) : PressureRigidity := by
  intro U Γ B p s I h
  obtain ⟨o, e, r, circle, symmetry⟩ := rotation U Γ B p s I h
  exact ⟨o, e, r, circle, symmetry, helicity U Γ B p s I h o e r circle symmetry,
    profile U Γ B p s I h⟩

end QS
