module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData5
public import QS.Data.CurveNoPoleIIReplayData4

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation141 : relation p37 p211 [(p34,p164), (p212,p151)] = true := by decide +kernel

theorem relation142 : relation p33 p213 [(p34,p166), (p214,p151)] = true := by decide +kernel

theorem relation143 : relation p37 p215 [(p34,p168), (p216,p151)] = true := by decide +kernel

theorem relation145 : relation p37 p217 [(p34,p170), (p218,p151)] = true := by decide +kernel

theorem relation146 : relation p37 p219 [(p34,p172), (p220,p151)] = true := by decide +kernel

theorem relation147 : relation p37 p221 [(p34,p174), (p222,p151)] = true := by decide +kernel

theorem relation148 : relation p37 p223 [(p34,p176), (p224,p151)] = true := by decide +kernel

theorem relation149 : relation p37 p225 [(p34,p178), (p226,p151)] = true := by decide +kernel

theorem relation150 : relation p37 p227 [(p34,p180), (p228,p151)] = true := by decide +kernel

theorem relation151 : relation p33 p229 [(p34,p182), (p230,p151)] = true := by decide +kernel

theorem relation152 : relation p37 p231 [(p34,p184), (p232,p151)] = true := by decide +kernel

theorem relation153 : relation p37 p233 [(p34,p186), (p234,p151)] = true := by decide +kernel

theorem relation154 : relation p37 p235 [(p34,p188), (p236,p151)] = true := by decide +kernel

theorem relation155 : relation p238 p237 [(p34,p190), (p239,p151)] = true := by decide +kernel

theorem relation156 : relation p37 p240 [(p34,p192), (p241,p151)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
