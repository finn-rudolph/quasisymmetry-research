module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData7
public import QS.Data.CurveNoPoleIIReplayData6

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation208 : relation p37 p328 [(p329,p309), (p330,p254)] = true := by decide +kernel

theorem relation209 : relation p37 p331 [(p34,p316), (p332,p312)] = true := by decide +kernel

theorem relation210 : relation p37 p333 [(p34,p320), (p334,p312)] = true := by decide +kernel

theorem relation211 : relation p37 p335 [(p34,p324), (p336,p312)] = true := by decide +kernel

theorem relation212 : relation p37 p337 [(p34,p314), (p338,p248)] = true := by decide +kernel

theorem relation213 : relation p37 p339 [(p34,p331), (p340,p248)] = true := by decide +kernel

theorem relation214 : relation p37 p341 [(p34,p318), (p342,p248)] = true := by decide +kernel

theorem relation215 : relation p37 p343 [(p34,p333), (p344,p248)] = true := by decide +kernel

theorem relation216 : relation p37 p345 [(p34,p322), (p342,p248)] = true := by decide +kernel

theorem relation217 : relation p37 p346 [(p34,p335), (p347,p248)] = true := by decide +kernel

theorem relation218 : relation p37 p348 [(p34,p326), (p349,p248)] = true := by decide +kernel

theorem relation219 : relation p37 p350 [(p34,p328), (p351,p248)] = true := by decide +kernel

theorem relation220 : relation p33 p352 [(p34,p260), (p37,p252)] = true := by decide +kernel

theorem relation221 : relation p37 p353 [(p34,p311), (p354,p252)] = true := by decide +kernel

theorem relation222 : relation p37 p355 [(p34,p269), (p34,p252)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
