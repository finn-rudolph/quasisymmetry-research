module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData17
public import QS.Data.CurveNoPoleIIReplayData16
public import QS.Data.CurveNoPoleIIReplayData15
public import QS.Data.CurveNoPoleIIReplayData18

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation437 : relation p37 p786 [(p777,p739)] = true := by decide +kernel

theorem relation438 : relation p779 p787 [(p788,p786), (p789,p724)] = true := by decide +kernel

theorem relation439 : relation p791 p790 [(p34,p787)] = true := by decide +kernel

theorem relation440 : relation p37 p792 [(p34,p790), (p793,p774)] = true := by decide +kernel

theorem relation441 : relation p37 p794 [(p777,p748)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
