module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData10
public import QS.Data.CurveNoPoleIIReplayData6
public import QS.Data.CurveNoPoleIIReplayData11

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation349 : relation p37 p596 [(p268,p564), (p597,p578)] = true := by decide +kernel

theorem relation350 : relation p37 p598 [(p580,p566), (p599,p578)] = true := by decide +kernel

theorem relation351 : relation p37 p600 [(p582,p568), (p601,p578)] = true := by decide +kernel

theorem relation352 : relation p37 p602 [(p582,p570), (p603,p578)] = true := by decide +kernel

theorem relation353 : relation p37 p604 [(p582,p572), (p605,p578)] = true := by decide +kernel

theorem relation354 : relation p37 p606 [(p582,p574), (p607,p578)] = true := by decide +kernel

theorem relation355 : relation p37 p608 [(p609,p576), (p610,p578)] = true := by decide +kernel

theorem relation356 : relation p37 p611 [(p612,p584), (p613,p581)] = true := by decide +kernel

theorem relation357 : relation p37 p614 [(p615,p586), (p616,p581)] = true := by decide +kernel

theorem relation358 : relation p37 p617 [(p618,p588), (p619,p581)] = true := by decide +kernel

theorem relation359 : relation p37 p620 [(p34,p590), (p621,p581)] = true := by decide +kernel

theorem relation360 : relation p37 p622 [(p615,p592), (p623,p581)] = true := by decide +kernel

theorem relation361 : relation p37 p624 [(p612,p594), (p625,p581)] = true := by decide +kernel

theorem relation362 : relation p37 p626 [(p615,p596), (p627,p581)] = true := by decide +kernel

theorem relation363 : relation p37 p628 [(p612,p598), (p629,p581)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
