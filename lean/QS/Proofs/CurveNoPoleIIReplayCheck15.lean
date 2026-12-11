module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData9
public import QS.Data.CurveNoPoleIIReplayData6
public import QS.Data.CurveNoPoleIIReplayData5
public import QS.Data.CurveNoPoleIIReplayData8

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation283 : relation p37 p472 [(p34,p462), (p473,p266)] = true := by decide +kernel

theorem relation285 : relation p37 p474 [(p34,p464), (p475,p266)] = true := by decide +kernel

theorem relation287 : relation p478 p477 [(p34,p258), (p208,p476)] = true := by decide +kernel

theorem relation288 : relation p478 p479 [(p34,p437), (p480,p476)] = true := by decide +kernel

theorem relation289 : relation p37 p481 [(p34,p439), (p482,p476)] = true := by decide +kernel

theorem relation290 : relation p37 p483 [(p34,p440), (p484,p476)] = true := by decide +kernel

theorem relation291 : relation p37 p485 [(p34,p442), (p486,p476)] = true := by decide +kernel

theorem relation292 : relation p37 p487 [(p34,p444), (p488,p476)] = true := by decide +kernel

theorem relation293 : relation p478 p489 [(p34,p446), (p490,p476)] = true := by decide +kernel

theorem relation294 : relation p37 p491 [(p34,p448), (p492,p476)] = true := by decide +kernel

theorem relation295 : relation p37 p493 [(p34,p450), (p494,p476)] = true := by decide +kernel

theorem relation296 : relation p37 p495 [(p34,p452), (p496,p476)] = true := by decide +kernel

theorem relation297 : relation p37 p497 [(p34,p454), (p498,p476)] = true := by decide +kernel

theorem relation298 : relation p37 p499 [(p34,p466), (p500,p476)] = true := by decide +kernel

theorem relation299 : relation p37 p501 [(p34,p468), (p502,p476)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
