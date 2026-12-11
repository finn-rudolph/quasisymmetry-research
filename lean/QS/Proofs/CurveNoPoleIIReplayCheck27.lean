module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData17
public import QS.Data.CurveNoPoleIIReplayData18
public import QS.Data.CurveNoPoleIIReplayData15
public import QS.Data.CurveNoPoleIIReplayData19
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData16

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation442 : relation p779 p795 [(p788,p794), (p796,p724)] = true := by decide +kernel

theorem relation443 : relation p791 p797 [(p34,p795)] = true := by decide +kernel

theorem relation444 : relation p37 p798 [(p34,p797), (p799,p774)] = true := by decide +kernel

theorem relation445 : relation p801 p800 [(p777,p746), (p777,p743)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
