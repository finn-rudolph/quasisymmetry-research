module

public import QS.Proofs.QuarticRigidityHalfQuotC52
public import QS.Proofs.QuarticRigidityHalfSplit

/-! Check the transfer in consecutive blocks. Cuts occur only where
the insertion into an empty list has cancelled the whole block.
No reordering of the recoded monomials is needed. -/

@[expose] public section

namespace QS.Quartic.Ellipse.Half.Split

open QS.Cert PressureInput

noncomputable section

set_option maxRecDepth 65536

def residue : CPoly :=
  addP (mulP face quotC52)
    (addP (shiftP 48 0 (recode RawHalf.pC52)) (negP (mulP [(1,20)] jetC52)))

theorem first : isNil (redP (residue.take 1533)) = true := by
  decide +kernel

def tail₁ := residue.drop 1533
theorem second : isNil (redP (tail₁.take 1885)) = true := by
  decide +kernel

def tail₂ := tail₁.drop 1885
theorem third : isNil (redP (tail₂.take 2318)) = true := by
  decide +kernel

def tail₃ := tail₂.drop 2318
theorem fourth : isNil (redP (tail₃.take 4338)) = true := by
  decide +kernel

def tail₄ := tail₃.drop 4338
theorem fifthBlock : isNil (redP tail₄) = true := by
  decide +kernel

theorem residue_check : isNil (redP residue) = true :=
  empty_split 1533 first (empty_split 1885 second (empty_split 2318 third
    (empty_split 4338 fourth fifthBlock)))

end

end QS.Quartic.Ellipse.Half.Split
