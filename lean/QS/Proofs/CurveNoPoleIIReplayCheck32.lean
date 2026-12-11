module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData20
public import QS.Data.CurveNoPoleIIReplayData16
public import QS.Data.CurveNoPoleIIReplayData21

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation453 : relation p37 p816 [(p34,p774), (p817,p815)] = true := by decide +kernel

theorem relation454 : relation p37 p818 [(p34,p805), (p819,p815)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
