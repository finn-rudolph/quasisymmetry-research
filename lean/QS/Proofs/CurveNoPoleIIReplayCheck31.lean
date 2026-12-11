module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData6
public import QS.Data.CurveNoPoleIIReplayData20
public import QS.Data.CurveNoPoleIIReplayData18
public import QS.Data.CurveNoPoleIIReplayData19

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation451 : relation p304 p812 [(p813,p792), (p814,p798)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
