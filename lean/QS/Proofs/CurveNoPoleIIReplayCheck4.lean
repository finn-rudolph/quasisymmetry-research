module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData4
public import QS.Data.CurveNoPoleIIReplayData3

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation107 : relation p37 p152 [(p34,p96), (p153,p93)] = true := by decide +kernel

theorem relation108 : relation p37 p154 [(p34,p98), (p155,p93)] = true := by decide +kernel

theorem relation109 : relation p37 p156 [(p34,p100), (p157,p93)] = true := by decide +kernel

theorem relation110 : relation p37 p158 [(p34,p102), (p159,p93)] = true := by decide +kernel

theorem relation112 : relation p37 p160 [(p34,p104), (p161,p93)] = true := by decide +kernel

theorem relation113 : relation p37 p162 [(p34,p106), (p163,p93)] = true := by decide +kernel

theorem relation114 : relation p37 p164 [(p34,p108), (p165,p93)] = true := by decide +kernel

theorem relation115 : relation p37 p166 [(p34,p110), (p167,p93)] = true := by decide +kernel

theorem relation116 : relation p37 p168 [(p34,p112), (p169,p93)] = true := by decide +kernel

theorem relation118 : relation p37 p170 [(p34,p114), (p171,p93)] = true := by decide +kernel

theorem relation119 : relation p37 p172 [(p34,p116), (p173,p93)] = true := by decide +kernel

theorem relation120 : relation p37 p174 [(p34,p118), (p175,p93)] = true := by decide +kernel

theorem relation121 : relation p37 p176 [(p34,p120), (p177,p93)] = true := by decide +kernel

theorem relation122 : relation p37 p178 [(p34,p122), (p179,p93)] = true := by decide +kernel

theorem relation123 : relation p37 p180 [(p34,p124), (p181,p93)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
