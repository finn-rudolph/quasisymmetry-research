module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData8
public import QS.Data.CurveNoPoleIIReplayData7
public import QS.Data.CurveNoPoleIIReplayData6
public import QS.Data.CurveNoPoleIIReplayData4

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation238 : relation p37 p385 [(p34,p368), (p386,p353)] = true := by decide +kernel

theorem relation239 : relation p37 p387 [(p34,p374), (p388,p353)] = true := by decide +kernel

theorem relation240 : relation p37 p389 [(p34,p355), (p298,p145)] = true := by decide +kernel

theorem relation241 : relation p37 p390 [(p315,p376), (p391,p145)] = true := by decide +kernel

theorem relation242 : relation p37 p392 [(p315,p377), (p393,p145)] = true := by decide +kernel

theorem relation243 : relation p37 p394 [(p34,p360), (p395,p145)] = true := by decide +kernel

theorem relation244 : relation p37 p396 [(p34,p379), (p397,p145)] = true := by decide +kernel

theorem relation245 : relation p37 p398 [(p315,p381), (p399,p145)] = true := by decide +kernel

theorem relation246 : relation p37 p400 [(p34,p383), (p401,p145)] = true := by decide +kernel

theorem relation247 : relation p37 p402 [(p315,p385), (p403,p145)] = true := by decide +kernel

theorem relation248 : relation p37 p404 [(p34,p370), (p405,p145)] = true := by decide +kernel

theorem relation249 : relation p37 p406 [(p34,p372), (p407,p145)] = true := by decide +kernel

theorem relation250 : relation p37 p408 [(p34,p387), (p409,p145)] = true := by decide +kernel

theorem relation251 : relation p37 p410 [(p34,p352), (p354,p250)] = true := by decide +kernel

theorem relation252 : relation p37 p411 [(p34,p389), (p412,p250)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
