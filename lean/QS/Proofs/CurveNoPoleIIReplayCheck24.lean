module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData5
public import QS.Data.CurveNoPoleIIReplayData15
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData14
public import QS.Data.CurveNoPoleIIReplayData10
public import QS.Data.CurveNoPoleIIReplayData16
public import QS.Data.CurveNoPoleIIReplayData9
public import QS.Data.CurveNoPoleIIReplayData6

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation406 : relation p238 p722 [(p34,p708), (p723,p548)] = true := by decide +kernel

theorem relation407 : relation p238 p724 [(p34,p693), (p725,p548)] = true := by decide +kernel

theorem relation408 : relation p238 p726 [(p34,p710), (p727,p548)] = true := by decide +kernel

theorem relation409 : relation p238 p728 [(p34,p712), (p729,p548)] = true := by decide +kernel

theorem relation410 : relation p238 p730 [(p34,p714), (p731,p548)] = true := by decide +kernel

theorem relation411 : relation p238 p732 [(p34,p716), (p733,p548)] = true := by decide +kernel

theorem relation412 : relation p238 p734 [(p34,p718), (p735,p548)] = true := by decide +kernel

theorem relation413 : relation p478 p736 [(p737,p720), (p738,p730)] = true := by decide +kernel

theorem relation414 : relation p478 p739 [(p737,p722), (p740,p730)] = true := by decide +kernel

theorem relation415 : relation p742 p741 [(p249,p726), (p249,p730)] = true := by decide +kernel

theorem relation416 : relation p478 p743 [(p744,p728), (p745,p730)] = true := by decide +kernel

theorem relation417 : relation p478 p746 [(p744,p732), (p747,p730)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
