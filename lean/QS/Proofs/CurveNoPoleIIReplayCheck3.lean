module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData3
public import QS.Data.CurveNoPoleIIReplayData2
public import QS.Data.CurveNoPoleIIReplayData4

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation89 : relation p37 p124 [(p34,p73), (p125,p31)] = true := by decide +kernel

theorem relation90 : relation p33 p126 [(p34,p75), (p127,p31)] = true := by decide +kernel

theorem relation91 : relation p37 p128 [(p34,p77), (p129,p31)] = true := by decide +kernel

theorem relation92 : relation p37 p130 [(p34,p79), (p131,p31)] = true := by decide +kernel

theorem relation93 : relation p37 p132 [(p34,p81), (p133,p31)] = true := by decide +kernel

theorem relation94 : relation p33 p134 [(p34,p83), (p135,p31)] = true := by decide +kernel

theorem relation95 : relation p33 p136 [(p34,p85), (p137,p31)] = true := by decide +kernel

theorem relation96 : relation p33 p138 [(p34,p87), (p139,p31)] = true := by decide +kernel

theorem relation97 : relation p37 p140 [(p34,p89), (p141,p31)] = true := by decide +kernel

theorem relation99 : relation p33 p142 [(p34,p91), (p143,p31)] = true := by decide +kernel

theorem relation100 : relation p37 p144 [(p34,p32), (p37,p93)] = true := by decide +kernel

theorem relation101 : relation p37 p145 [(p34,p36), (p146,p93)] = true := by decide +kernel

theorem relation102 : relation p37 p147 [(p34,p39), (p148,p93)] = true := by decide +kernel

theorem relation103 : relation p37 p149 [(p34,p41), (p150,p93)] = true := by decide +kernel

theorem relation106 : relation p37 p151 [(p34,p94), (p33,p93)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
