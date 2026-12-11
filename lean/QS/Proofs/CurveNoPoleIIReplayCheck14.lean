module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData9
public import QS.Data.CurveNoPoleIIReplayData8
public import QS.Data.CurveNoPoleIIReplayData4
public import QS.Data.CurveNoPoleIIReplayData6

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation268 : relation p37 p442 [(p34,p413), (p443,p144)] = true := by decide +kernel

theorem relation269 : relation p37 p444 [(p34,p415), (p445,p144)] = true := by decide +kernel

theorem relation270 : relation p37 p446 [(p34,p417), (p447,p144)] = true := by decide +kernel

theorem relation271 : relation p37 p448 [(p34,p419), (p449,p144)] = true := by decide +kernel

theorem relation272 : relation p37 p450 [(p34,p421), (p451,p144)] = true := by decide +kernel

theorem relation273 : relation p37 p452 [(p34,p423), (p453,p144)] = true := by decide +kernel

theorem relation274 : relation p37 p454 [(p34,p425), (p455,p144)] = true := by decide +kernel

theorem relation275 : relation p37 p456 [(p34,p427), (p457,p144)] = true := by decide +kernel

theorem relation276 : relation p37 p458 [(p34,p429), (p459,p144)] = true := by decide +kernel

theorem relation277 : relation p37 p460 [(p34,p431), (p461,p144)] = true := by decide +kernel

theorem relation278 : relation p37 p462 [(p34,p433), (p463,p144)] = true := by decide +kernel

theorem relation279 : relation p37 p464 [(p34,p435), (p465,p144)] = true := by decide +kernel

theorem relation280 : relation p37 p466 [(p34,p456), (p467,p266)] = true := by decide +kernel

theorem relation281 : relation p37 p468 [(p34,p458), (p469,p266)] = true := by decide +kernel

theorem relation282 : relation p37 p470 [(p34,p460), (p471,p266)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
