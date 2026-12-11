module

public import QS.Proofs.CurveNoPoleIModel
public import QS.Proofs.CurveNoPoleIResponse
import Mathlib.Tactic

namespace QS.CurveNoPoleIProof
open Cert
namespace Response

private theorem boundedOne (i : Fin 12) :
    check .boundedOne (Formal.Bounded.face i) (Formal.Bounded.faceDen i) (Indicial.R1.rows i) := by
  fin_cases i <;> decide +kernel

private theorem boundedTwo (i : Fin 12) :
    check .boundedTwo (Formal.Bounded.face i) (Formal.Bounded.faceDen i) (Indicial.R2.rows i) := by
  fin_cases i <;> decide +kernel

-- The twelve wall rows include the 120-term degree-six jet face.
set_option maxHeartbeats 2000000 in
private theorem fourThirds (i : Fin 12) :
    check .wallFourThirds (Formal.Wall.face i) (Formal.Wall.faceDen i) (Indicial.S43.rows i) := by
  fin_cases i <;> decide +kernel

-- The twelve wall rows include the 120-term degree-six jet face.
set_option maxHeartbeats 2000000 in
private theorem two (i : Fin 12) :
    check .wallTwo (Formal.Wall.face i) (Formal.Wall.faceDen i) (Indicial.S2.rows i) := by
  fin_cases i <;> decide +kernel

public theorem checked (ch : FiniteChart) (i : Fin 12) :
    check ch (Formal.face (isWall ch) i) (Formal.faceDen (isWall ch) i) (forms ch i) := by
  cases ch with
  | boundedOne => exact boundedOne i
  | boundedTwo => exact boundedTwo i
  | wallFourThirds => exact fourThirds i
  | wallTwo | wallPlus | wallMinus => exact two i

end Response
end QS.CurveNoPoleIProof
