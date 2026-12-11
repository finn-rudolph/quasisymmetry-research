module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData5
public import QS.Data.CurveNoPoleIIReplayData4
public import QS.Data.CurveNoPoleIIReplayData6

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation157 : relation p33 p242 [(p34,p194), (p243,p151)] = true := by decide +kernel

theorem relation158 : relation p37 p244 [(p34,p196), (p245,p151)] = true := by decide +kernel

theorem relation160 : relation p208 p246 [(p34,p198), (p247,p151)] = true := by decide +kernel

theorem relation161 : relation p208 p248 [(p34,p147), (p249,p207)] = true := by decide +kernel

theorem relation162 : relation p37 p250 [(p34,p200), (p251,p207)] = true := by decide +kernel

theorem relation163 : relation p37 p252 [(p34,p201), (p253,p207)] = true := by decide +kernel

theorem relation164 : relation p37 p254 [(p34,p203), (p255,p207)] = true := by decide +kernel

theorem relation165 : relation p37 p256 [(p34,p205), (p257,p207)] = true := by decide +kernel

theorem relation167 : relation p37 p258 [(p34,p209), (p259,p207)] = true := by decide +kernel

theorem relation168 : relation p37 p260 [(p34,p211), (p261,p207)] = true := by decide +kernel

theorem relation169 : relation p37 p262 [(p34,p213), (p263,p207)] = true := by decide +kernel

theorem relation170 : relation p37 p264 [(p34,p215), (p265,p207)] = true := by decide +kernel

theorem relation172 : relation p37 p266 [(p34,p217), (p161,p207)] = true := by decide +kernel

theorem relation173 : relation p37 p267 [(p34,p219), (p268,p207)] = true := by decide +kernel

theorem relation174 : relation p37 p269 [(p34,p221), (p270,p207)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
