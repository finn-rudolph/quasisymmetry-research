module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData6
public import QS.Data.CurveNoPoleIIReplayData4
public import QS.Data.CurveNoPoleIIReplayData7

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation193 : relation p33 p301 [(p34,p283), (p302,p256)] = true := by decide +kernel

theorem relation194 : relation p33 p303 [(p34,p291), (p304,p256)] = true := by decide +kernel

theorem relation195 : relation p37 p305 [(p34,p297), (p34,p149)] = true := by decide +kernel

theorem relation196 : relation p37 p306 [(p34,p299), (p307,p149)] = true := by decide +kernel

theorem relation197 : relation p37 p308 [(p34,p301), (p307,p149)] = true := by decide +kernel

theorem relation198 : relation p37 p309 [(p34,p303), (p310,p149)] = true := by decide +kernel

theorem relation199 : relation p37 p311 [(p34,p262), (p33,p254)] = true := by decide +kernel

theorem relation200 : relation p37 p312 [(p34,p295), (p313,p254)] = true := by decide +kernel

theorem relation201 : relation p37 p314 [(p161,p271), (p315,p254)] = true := by decide +kernel

theorem relation202 : relation p37 p316 [(p298,p305), (p317,p254)] = true := by decide +kernel

theorem relation203 : relation p37 p318 [(p34,p277), (p319,p254)] = true := by decide +kernel

theorem relation204 : relation p37 p320 [(p34,p306), (p321,p254)] = true := by decide +kernel

theorem relation205 : relation p37 p322 [(p34,p281), (p323,p254)] = true := by decide +kernel

theorem relation206 : relation p37 p324 [(p34,p308), (p325,p254)] = true := by decide +kernel

theorem relation207 : relation p37 p326 [(p34,p289), (p327,p254)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
