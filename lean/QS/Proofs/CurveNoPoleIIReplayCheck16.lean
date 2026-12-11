module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData9
public import QS.Data.CurveNoPoleIIReplayData10

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation300 : relation p37 p503 [(p34,p470), (p504,p476)] = true := by decide +kernel

theorem relation301 : relation p37 p505 [(p34,p472), (p506,p476)] = true := by decide +kernel

theorem relation302 : relation p37 p507 [(p34,p474), (p508,p476)] = true := by decide +kernel

theorem relation304 : relation p37 p510 [(p34,p483), (p511,p509)] = true := by decide +kernel

theorem relation305 : relation p37 p512 [(p34,p485), (p513,p509)] = true := by decide +kernel

theorem relation306 : relation p37 p514 [(p34,p487), (p515,p509)] = true := by decide +kernel

theorem relation307 : relation p37 p516 [(p34,p491), (p517,p509)] = true := by decide +kernel

theorem relation308 : relation p37 p518 [(p34,p493), (p519,p509)] = true := by decide +kernel

theorem relation309 : relation p37 p520 [(p34,p495), (p521,p509)] = true := by decide +kernel

theorem relation310 : relation p37 p522 [(p34,p497), (p523,p509)] = true := by decide +kernel

theorem relation311 : relation p37 p524 [(p34,p501), (p525,p509)] = true := by decide +kernel

theorem relation312 : relation p37 p526 [(p34,p503), (p527,p509)] = true := by decide +kernel

theorem relation313 : relation p37 p528 [(p34,p505), (p529,p509)] = true := by decide +kernel

theorem relation315 : relation p37 p531 [(p34,p512), (p532,p530)] = true := by decide +kernel

theorem relation316 : relation p37 p533 [(p34,p514), (p534,p530)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
