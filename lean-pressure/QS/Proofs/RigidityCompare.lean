module

public import QS.Statements.Rigidity
public import QS.Statements.PressureRigidity
import QS.Proofs.RigidityScope

/-! `QS.Rigidity` contains the frozen `QS.PressureRigidity` (lane M274): an angular filling
is a quasisymmetric filling without a level of constant strength, so the helicity clause
applies to every level. The proof of `QS.Rigidity` does not use this file. -/

namespace QS

public theorem pressureRigidity_of_rigidity (h : Rigidity) : PressureRigidity := by
  intro U Γ B p s I hF
  obtain ⟨o, e, r, hc, hrot, -, hhel, -, hff⟩ := h U Γ B p s I hF.isQuasisymmetricFilling
  exact ⟨o, e, r, hc, hrot, fun t ht => hhel t ht (hF.not_hasConstantStrength ht), hff⟩

end QS
