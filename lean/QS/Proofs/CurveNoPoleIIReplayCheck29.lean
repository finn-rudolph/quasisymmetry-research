module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData20
public import QS.Data.CurveNoPoleIIReplayData17
public import QS.Data.CurveNoPoleIIReplayData18

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation448 : relation p806 p805 [(p807,p784), (p808,p792)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
