module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData24
public import QS.Data.CurveNoPoleIIReplayData20
public import QS.Data.CurveNoPoleIIReplayData21
public import QS.Data.CurveNoPoleIIReplayData22
public import QS.Data.CurveNoPoleIIReplayData17
public import QS.Data.CurveNoPoleIIReplayData18
public import QS.Data.CurveNoPoleIIReplayData25
public import QS.Data.CurveNoPoleIIReplayData26

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation460 : relation p37 p827 [(p34,p818), (p828,p824)] = true := by decide +kernel

theorem relation462 : relation p37 p829 [(p34,p820), (p830,p824)] = true := by decide +kernel

theorem relation463 : relation p37 p831 [(p34,p822), (p832,p824)] = true := by decide +kernel

theorem relation465 : relation p783 p834 [(p34,p833)] = true := by decide +kernel

theorem relation467 : relation p791 p836 [(p34,p835)] = true := by decide +kernel

theorem relation469 : relation p783 p838 [(p34,p837)] = true := by decide +kernel

theorem relation471 : relation p33 p840 [(p841,p825), (p842,p839)] = true := by decide +kernel

theorem relation472 : relation p37 p843 [(p844,p829), (p845,p839)] = true := by decide +kernel

theorem relation473 : relation p37 p846 [(p847,p827), (p848,p839)] = true := by decide +kernel

theorem relation478 : relation p852 p851 [(p34,p834)] = true := by decide +kernel

theorem relation479 : relation p839 p853 [(p34,p836)] = true := by decide +kernel

theorem relation480 : relation p839 p854 [(p34,p838)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
