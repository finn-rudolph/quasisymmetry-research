module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData22
public import QS.Data.CurveNoPoleIIReplayData20
public import QS.Data.CurveNoPoleIIReplayData23
public import QS.Data.CurveNoPoleIIReplayData24

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation457 : relation p37 p822 [(p34,p812), (p823,p815)] = true := by decide +kernel

theorem relation459 : relation p37 p825 [(p34,p816), (p826,p824)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
