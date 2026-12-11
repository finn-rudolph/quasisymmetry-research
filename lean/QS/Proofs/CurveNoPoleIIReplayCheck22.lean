module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData14
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData10
public import QS.Data.CurveNoPoleIIReplayData12
public import QS.Data.CurveNoPoleIIReplayData13

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation391 : relation p691 p690 [(p34,p617), (p692,p579)] = true := by decide +kernel

theorem relation392 : relation p694 p693 [(p34,p652), (p695,p579)] = true := by decide +kernel

theorem relation393 : relation p686 p696 [(p34,p667), (p697,p579)] = true := by decide +kernel

theorem relation394 : relation p699 p698 [(p34,p679), (p700,p579)] = true := by decide +kernel

theorem relation395 : relation p686 p701 [(p34,p671), (p702,p579)] = true := by decide +kernel

theorem relation396 : relation p699 p703 [(p34,p681), (p704,p579)] = true := by decide +kernel

theorem relation397 : relation p691 p705 [(p34,p683), (p706,p579)] = true := by decide +kernel

theorem relation398 : relation p37 p707 [(p34,p688), (p655,p685)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
