module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData6
public import QS.Data.CurveNoPoleIIReplayData14
public import QS.Data.CurveNoPoleIIReplayData7
public import QS.Data.CurveNoPoleIIReplayData13
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData15
public import QS.Data.CurveNoPoleIIReplayData10

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation399 : relation p304 p708 [(p329,p690), (p709,p685)] = true := by decide +kernel

theorem relation400 : relation p37 p710 [(p34,p696), (p711,p685)] = true := by decide +kernel

theorem relation401 : relation p37 p712 [(p34,p698), (p713,p685)] = true := by decide +kernel

theorem relation402 : relation p37 p714 [(p34,p701), (p715,p685)] = true := by decide +kernel

theorem relation403 : relation p37 p716 [(p34,p703), (p717,p685)] = true := by decide +kernel

theorem relation404 : relation p304 p718 [(p34,p705), (p719,p685)] = true := by decide +kernel

theorem relation405 : relation p33 p720 [(p34,p707), (p721,p548)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
