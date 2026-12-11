module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData2
public import QS.Data.CurveNoPoleIIReplayData0
public import QS.Data.CurveNoPoleIIReplayData3

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation56 : relation p37 p65 [(p34,p16), (p66,p30)] = true := by decide +kernel

theorem relation57 : relation p33 p67 [(p34,p17), (p68,p30)] = true := by decide +kernel

theorem relation58 : relation p37 p69 [(p34,p18), (p70,p30)] = true := by decide +kernel

theorem relation59 : relation p37 p71 [(p34,p19), (p72,p30)] = true := by decide +kernel

theorem relation60 : relation p37 p73 [(p34,p20), (p74,p30)] = true := by decide +kernel

theorem relation61 : relation p37 p75 [(p34,p21), (p76,p30)] = true := by decide +kernel

theorem relation62 : relation p37 p77 [(p34,p22), (p78,p30)] = true := by decide +kernel

theorem relation63 : relation p37 p79 [(p34,p23), (p80,p30)] = true := by decide +kernel

theorem relation64 : relation p37 p81 [(p34,p24), (p82,p30)] = true := by decide +kernel

theorem relation65 : relation p37 p83 [(p34,p25), (p84,p30)] = true := by decide +kernel

theorem relation66 : relation p37 p85 [(p34,p26), (p86,p30)] = true := by decide +kernel

theorem relation67 : relation p37 p87 [(p34,p27), (p88,p30)] = true := by decide +kernel

theorem relation68 : relation p33 p89 [(p34,p28), (p90,p30)] = true := by decide +kernel

theorem relation70 : relation p37 p91 [(p34,p29), (p92,p30)] = true := by decide +kernel

theorem relation71 : relation p37 p93 [(p34,p0), (p34,p31)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
