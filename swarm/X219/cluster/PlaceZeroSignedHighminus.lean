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

theorem ok_minus_h : subOk (move (-1)) (signPoly rowQ3) = true := by decide +kernel
theorem minus_h : checkFour rowQ3 (-1) 6 minusH = true := by decide +kernel

end QS.PressurePlace.SignedZero
