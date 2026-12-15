module

public import QS.Proofs.PlaceZeroSignedFaces
import QS.Lib.CertSum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

@[expose] public section

namespace QS.PressurePlace.SignedZero

open scoped LaurentSeries WithZero
open Face Cert Rows

theorem ok_plus_h : subOk (move 1) (signPoly rowQ3) = true := sorry
theorem plus_h : checkFour rowQ3 1 6 plusH = true := sorry

end QS.PressurePlace.SignedZero
