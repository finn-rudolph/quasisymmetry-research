module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData8
public import QS.Data.CurveNoPoleIIReplayData6
public import QS.Data.CurveNoPoleIIReplayData4
public import QS.Data.CurveNoPoleIIReplayData7

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation253 : relation p37 p413 [(p34,p390), (p414,p250)] = true := by decide +kernel

theorem relation254 : relation p37 p415 [(p34,p392), (p416,p250)] = true := by decide +kernel

theorem relation255 : relation p37 p417 [(p34,p394), (p418,p250)] = true := by decide +kernel

theorem relation256 : relation p37 p419 [(p34,p396), (p420,p250)] = true := by decide +kernel

theorem relation257 : relation p37 p421 [(p34,p398), (p422,p250)] = true := by decide +kernel

theorem relation258 : relation p37 p423 [(p34,p400), (p424,p250)] = true := by decide +kernel

theorem relation259 : relation p37 p425 [(p34,p402), (p426,p250)] = true := by decide +kernel

theorem relation260 : relation p37 p427 [(p161,p285), (p428,p250)] = true := by decide +kernel

theorem relation261 : relation p37 p429 [(p34,p404), (p430,p250)] = true := by decide +kernel

theorem relation262 : relation p37 p431 [(p34,p406), (p432,p250)] = true := by decide +kernel

theorem relation263 : relation p37 p433 [(p34,p408), (p434,p250)] = true := by decide +kernel

theorem relation264 : relation p33 p435 [(p34,p293), (p436,p250)] = true := by decide +kernel

theorem relation265 : relation p37 p437 [(p34,p410), (p438,p144)] = true := by decide +kernel

theorem relation266 : relation p37 p439 [(p34,p267), (p338,p144)] = true := by decide +kernel

theorem relation267 : relation p37 p440 [(p34,p411), (p441,p144)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
