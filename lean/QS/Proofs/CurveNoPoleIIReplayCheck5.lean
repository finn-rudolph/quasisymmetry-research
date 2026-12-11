module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData4
public import QS.Data.CurveNoPoleIIReplayData3
public import QS.Data.CurveNoPoleIIReplayData5

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation124 : relation p37 p182 [(p34,p126), (p183,p93)] = true := by decide +kernel

theorem relation125 : relation p37 p184 [(p34,p128), (p185,p93)] = true := by decide +kernel

theorem relation126 : relation p37 p186 [(p34,p130), (p187,p93)] = true := by decide +kernel

theorem relation127 : relation p37 p188 [(p34,p132), (p189,p93)] = true := by decide +kernel

theorem relation128 : relation p37 p190 [(p34,p134), (p191,p93)] = true := by decide +kernel

theorem relation129 : relation p37 p192 [(p34,p136), (p193,p93)] = true := by decide +kernel

theorem relation130 : relation p37 p194 [(p34,p138), (p195,p93)] = true := by decide +kernel

theorem relation131 : relation p37 p196 [(p34,p140), (p197,p93)] = true := by decide +kernel

theorem relation133 : relation p37 p198 [(p34,p142), (p199,p93)] = true := by decide +kernel

theorem relation134 : relation p37 p200 [(p34,p152), (p161,p151)] = true := by decide +kernel

theorem relation135 : relation p37 p201 [(p34,p154), (p202,p151)] = true := by decide +kernel

theorem relation136 : relation p37 p203 [(p34,p156), (p204,p151)] = true := by decide +kernel

theorem relation137 : relation p37 p205 [(p34,p158), (p206,p151)] = true := by decide +kernel

theorem relation139 : relation p208 p207 [(p34,p160), (p34,p151)] = true := by decide +kernel

theorem relation140 : relation p37 p209 [(p34,p162), (p210,p151)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
