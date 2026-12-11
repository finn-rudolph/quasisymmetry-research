module

public import QS.Statements.CurveNoPoleI
import QS.Proofs.CurveNoPoleIReduction
import QS.Proofs.CurveNoPoleIFirst
import QS.Proofs.CurveNoPoleISources
import QS.Proofs.CurveNoPoleIR1Finite
import QS.Proofs.CurveNoPoleIR2Finite
import QS.Proofs.CurveNoPoleIR43SqrtFinite
import QS.Proofs.CurveNoPoleIR2SqrtFiniteW2ne1
import QS.Proofs.CurveNoPoleIR2SqrtFiniteW0p1
import QS.Proofs.CurveNoPoleIR2SqrtFiniteW0m1

namespace QS
open CurveNoPoleIProof

public theorem CurveNoPoleI.proof : CurveNoPoleI := by
  apply of_ramified
  intro s k φ B n h
  obtain ⟨ch,m,φ',B',hl⟩ := h.liftChart
  obtain ⟨ψ,V,hc⟩ := hl.canonical
  have H := hc.solution
  cases ch with
  | boundedOne => exact exclude_boundedOne _ H
  | boundedTwo => exact exclude_boundedTwo _ H
  | wallFourThirds => exact exclude_wallFourThirds _ H
  | wallTwo => exact exclude_wallTwo _ H
  | wallPlus => exact exclude_wallPlus _ H
  | wallMinus => exact exclude_wallMinus _ H

end QS
