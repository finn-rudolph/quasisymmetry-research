module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData11
public import QS.Data.CurveNoPoleIIReplayData10
public import QS.Data.CurveNoPoleIIReplayData4
public import QS.Data.CurveNoPoleIIReplayData12
public import QS.Data.CurveNoPoleIIReplayData7

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation364 : relation p37 p630 [(p631,p600), (p632,p581)] = true := by decide +kernel

theorem relation365 : relation p37 p633 [(p634,p602), (p635,p581)] = true := by decide +kernel

theorem relation366 : relation p37 p636 [(p615,p604), (p637,p581)] = true := by decide +kernel

theorem relation367 : relation p37 p638 [(p639,p606), (p640,p581)] = true := by decide +kernel

theorem relation368 : relation p37 p641 [(p642,p608), (p643,p581)] = true := by decide +kernel

theorem relation369 : relation p37 p644 [(p34,p633), (p642,p630)] = true := by decide +kernel

theorem relation370 : relation p37 p645 [(p161,p636), (p646,p630)] = true := by decide +kernel

theorem relation371 : relation p37 p647 [(p161,p638), (p648,p630)] = true := by decide +kernel

theorem relation372 : relation p650 p649 [(p371,p641), (p651,p630)] = true := by decide +kernel

theorem relation373 : relation p37 p652 [(p653,p620), (p580,p649)] = true := by decide +kernel

theorem relation374 : relation p37 p654 [(p655,p622), (p656,p649)] = true := by decide +kernel

theorem relation375 : relation p37 p657 [(p329,p624), (p658,p649)] = true := by decide +kernel

theorem relation376 : relation p37 p659 [(p655,p626), (p660,p649)] = true := by decide +kernel

theorem relation377 : relation p37 p661 [(p329,p628), (p662,p649)] = true := by decide +kernel

theorem relation378 : relation p37 p663 [(p34,p645), (p664,p649)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
