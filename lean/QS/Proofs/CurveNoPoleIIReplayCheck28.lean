module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData17
public import QS.Data.CurveNoPoleIIReplayData19
public import QS.Data.CurveNoPoleIIReplayData15
public import QS.Data.CurveNoPoleIIReplayData18
public import QS.Data.CurveNoPoleIIReplayData1

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation446 : relation p779 p802 [(p788,p800), (p803,p724)] = true := by decide +kernel

theorem relation447 : relation p791 p804 [(p34,p802)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
