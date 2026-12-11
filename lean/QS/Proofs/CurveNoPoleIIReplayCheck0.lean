module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData0

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation37 : relation p33 p32 [(p34,p1), (p35,p30)] = true := by decide +kernel

theorem relation38 : relation p37 p36 [(p34,p2), (p38,p30)] = true := by decide +kernel

theorem relation39 : relation p37 p39 [(p34,p3), (p40,p30)] = true := by decide +kernel

theorem relation40 : relation p37 p41 [(p34,p4), (p42,p30)] = true := by decide +kernel

theorem relation43 : relation p37 p43 [(p34,p5), (p44,p30)] = true := by decide +kernel

theorem relation44 : relation p37 p45 [(p34,p6), (p46,p30)] = true := by decide +kernel

theorem relation45 : relation p37 p47 [(p34,p7), (p48,p30)] = true := by decide +kernel

theorem relation46 : relation p37 p49 [(p34,p8), (p50,p30)] = true := by decide +kernel

theorem relation47 : relation p37 p51 [(p34,p9), (p52,p30)] = true := by decide +kernel

theorem relation49 : relation p37 p53 [(p34,p10), (p54,p30)] = true := by decide +kernel

theorem relation50 : relation p37 p55 [(p34,p11), (p56,p30)] = true := by decide +kernel

theorem relation51 : relation p37 p57 [(p34,p12), (p58,p30)] = true := by decide +kernel

theorem relation52 : relation p37 p59 [(p34,p13), (p60,p30)] = true := by decide +kernel

theorem relation53 : relation p37 p61 [(p34,p14), (p62,p30)] = true := by decide +kernel

theorem relation55 : relation p37 p63 [(p34,p15), (p64,p30)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
