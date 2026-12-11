module

public import QS.Proofs.CurveNoPoleIModel
import Mathlib.Tactic

namespace QS.CurveNoPoleIProof.Formal.Wall

public theorem verified (j : Fin 38) :
    agrees (expected true args j) (args j) = true := by
  fin_cases j <;> decide +kernel

end QS.CurveNoPoleIProof.Formal.Wall
