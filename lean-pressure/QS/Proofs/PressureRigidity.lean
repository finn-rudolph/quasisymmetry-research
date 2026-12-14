module

public import QS.Statements.AngularRigidity
public import QS.Statements.PreferredHelicity
public import QS.Statements.ForceFreeProfile
public import QS.Statements.PressureRigidity
import QS.Proofs.AngularRigidity
import QS.Proofs.PreferredHelicity
import QS.Proofs.ForceFreeProfile

/-! Companion 44, lane M239. `PressureRigidity_of` derives 44 from 41, 42 and 43 with these
three as explicit antecedents and no other premise. The point `o`, the unit vector `e` and the
radius `r` come from 41 once; 42 is applied to that same circle and rotation, so the axis
clause, the rotation clause and the helicity clause share `o`, `e`, `r`. The proof applies the
implication to the three proof terms. -/

namespace QS

/-- The full implication 41 ∧ 42 ∧ 43 → 44. -/
public theorem PressureRigidity_of (h41 : AngularRigidity) (h42 : PreferredHelicity)
    (h43 : ForceFreeProfile) : PressureRigidity := by
  intro U Γ B p s I hF
  obtain ⟨o, e, r, hcircle, hrot⟩ := h41 U Γ B p s I hF
  exact ⟨o, e, r, hcircle, hrot, h42 U Γ B p s I hF o e r hcircle hrot, h43 U Γ B p s I hF⟩

end QS

public theorem QS.PressureRigidity.proof : QS.PressureRigidity :=
  QS.PressureRigidity_of QS.AngularRigidity.proof QS.PreferredHelicity.proof
    QS.ForceFreeProfile.proof
