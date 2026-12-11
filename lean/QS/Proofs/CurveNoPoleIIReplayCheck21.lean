module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData12
public import QS.Data.CurveNoPoleIIReplayData11
public import QS.Data.CurveNoPoleIIReplayData4
public import QS.Data.CurveNoPoleIIReplayData13
public import QS.Data.CurveNoPoleIIReplayData10

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation379 : relation p37 p665 [(p34,p647), (p666,p649)] = true := by decide +kernel

theorem relation380 : relation p37 p667 [(p34,p654), (p668,p644)] = true := by decide +kernel

theorem relation381 : relation p37 p669 [(p161,p657), (p670,p644)] = true := by decide +kernel

theorem relation382 : relation p37 p671 [(p34,p659), (p672,p644)] = true := by decide +kernel

theorem relation383 : relation p37 p673 [(p161,p661), (p674,p644)] = true := by decide +kernel

theorem relation384 : relation p37 p675 [(p34,p663), (p676,p644)] = true := by decide +kernel

theorem relation385 : relation p37 p677 [(p642,p665), (p678,p644)] = true := by decide +kernel

theorem relation386 : relation p37 p679 [(p34,p669), (p680,p675)] = true := by decide +kernel

theorem relation387 : relation p37 p681 [(p34,p673), (p682,p675)] = true := by decide +kernel

theorem relation388 : relation p37 p683 [(p34,p677), (p684,p675)] = true := by decide +kernel

theorem relation389 : relation p686 p685 [(p34,p611), (p687,p579)] = true := by decide +kernel

theorem relation390 : relation p686 p688 [(p34,p614), (p689,p579)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
