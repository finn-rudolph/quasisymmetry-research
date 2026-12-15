module

public import QS.Proofs.QuarticRigidityHalfQuotC52
public import QS.Proofs.QuarticRigidityHalfSplitTransfer

/-! Final Laurent comparison, separated from the monomial checks
to release the kernel reduction cache. -/

@[expose] public section

namespace QS.Quartic.Ellipse.Half

open QS.Cert PressureInput Tables

set_option maxRecDepth 65536

theorem transferRemainder :
    isNil (redP (addP (mulP face quotC52)
      (addP (shiftP 48 0 (recode RawHalf.pC52)) (negP (mulP [(1,20)] jetC52))))) = true :=
  Split.residue_check

theorem transferC52 : transfer RawHalf.pC52 jetC52 quotC52 48 = true := by
  unfold transfer
  rw [Bool.and_eq_true]
  exact ⟨transferGuard, transferRemainder⟩

end QS.Quartic.Ellipse.Half
