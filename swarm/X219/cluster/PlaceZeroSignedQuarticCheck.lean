module

public import QS.Proofs.PlaceZeroSignedQuarticLimit
public import QS.Proofs.PlaceZeroSignedQuarticGerm
import QS.Lib.CertSum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! The closed checks for the unrestricted fourth-degree row. -/

@[expose] public section

namespace QS.PressurePlace.SignedZero.Quartic

open scoped LaurentSeries WithZero
open Cert Rows Face

noncomputable section

def checkE (N : ℕ) (P : CPoly) : Bool :=
  decide (N ≠ 0) && noSeven P && validE P &&
    good weightE neutral 9 0 (movedE P) && initialE N (movedE P)

-- The terminal table combines the degree-four shape and both differentiated
-- columns. The pilot stages alone require deep recursion and large proofs.
set_option maxRecDepth 1000000 in
set_option maxHeartbeats 8000000 in
theorem exceptional_check : checkE (denom terminalE) (column terminalE) = true := by decide +kernel

end

end QS.PressurePlace.SignedZero.Quartic
