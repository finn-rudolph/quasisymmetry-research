module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData6
public import QS.Data.CurveNoPoleIIReplayData5

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation175 : relation p33 p271 [(p34,p223), (p272,p207)] = true := by decide +kernel

theorem relation176 : relation p37 p273 [(p34,p225), (p274,p207)] = true := by decide +kernel

theorem relation177 : relation p37 p275 [(p34,p227), (p276,p207)] = true := by decide +kernel

theorem relation178 : relation p37 p277 [(p34,p229), (p278,p207)] = true := by decide +kernel

theorem relation179 : relation p37 p279 [(p34,p231), (p280,p207)] = true := by decide +kernel

theorem relation180 : relation p37 p281 [(p34,p233), (p282,p207)] = true := by decide +kernel

theorem relation181 : relation p37 p283 [(p34,p235), (p284,p207)] = true := by decide +kernel

theorem relation182 : relation p37 p285 [(p34,p237), (p286,p207)] = true := by decide +kernel

theorem relation183 : relation p37 p287 [(p34,p240), (p288,p207)] = true := by decide +kernel

theorem relation184 : relation p37 p289 [(p34,p242), (p290,p207)] = true := by decide +kernel

theorem relation185 : relation p37 p291 [(p34,p244), (p292,p207)] = true := by decide +kernel

theorem relation187 : relation p37 p293 [(p34,p246), (p294,p207)] = true := by decide +kernel

theorem relation189 : relation p33 p295 [(p34,p264), (p296,p256)] = true := by decide +kernel

theorem relation191 : relation p37 p297 [(p34,p273), (p298,p256)] = true := by decide +kernel

theorem relation192 : relation p33 p299 [(p34,p279), (p300,p256)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
