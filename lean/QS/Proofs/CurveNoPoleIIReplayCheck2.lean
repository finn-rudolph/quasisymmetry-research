module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData3
public import QS.Data.CurveNoPoleIIReplayData2

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation72 : relation p33 p94 [(p34,p43), (p95,p31)] = true := by decide +kernel

theorem relation73 : relation p37 p96 [(p34,p45), (p97,p31)] = true := by decide +kernel

theorem relation74 : relation p37 p98 [(p34,p47), (p99,p31)] = true := by decide +kernel

theorem relation75 : relation p37 p100 [(p34,p49), (p101,p31)] = true := by decide +kernel

theorem relation76 : relation p37 p102 [(p34,p51), (p103,p31)] = true := by decide +kernel

theorem relation78 : relation p33 p104 [(p34,p53), (p105,p31)] = true := by decide +kernel

theorem relation79 : relation p33 p106 [(p34,p55), (p107,p31)] = true := by decide +kernel

theorem relation80 : relation p37 p108 [(p34,p57), (p109,p31)] = true := by decide +kernel

theorem relation81 : relation p33 p110 [(p34,p59), (p111,p31)] = true := by decide +kernel

theorem relation82 : relation p37 p112 [(p34,p61), (p113,p31)] = true := by decide +kernel

theorem relation84 : relation p33 p114 [(p34,p63), (p115,p31)] = true := by decide +kernel

theorem relation85 : relation p37 p116 [(p34,p65), (p117,p31)] = true := by decide +kernel

theorem relation86 : relation p37 p118 [(p34,p67), (p119,p31)] = true := by decide +kernel

theorem relation87 : relation p37 p120 [(p34,p69), (p121,p31)] = true := by decide +kernel

theorem relation88 : relation p37 p122 [(p34,p71), (p123,p31)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
