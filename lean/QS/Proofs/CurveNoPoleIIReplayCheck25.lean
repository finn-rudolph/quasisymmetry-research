module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData9
public import QS.Data.CurveNoPoleIIReplayData16
public import QS.Data.CurveNoPoleIIReplayData15
public import QS.Data.CurveNoPoleIIReplayData6
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData17

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation418 : relation p478 p748 [(p737,p734), (p749,p730)] = true := by decide +kernel

theorem relation420 : relation p304 p751 [(p34,p736), (p752,p750)] = true := by decide +kernel

theorem relation421 : relation p304 p753 [(p34,p739), (p754,p750)] = true := by decide +kernel

theorem relation422 : relation p37 p755 [(p34,p724), (p756,p750)] = true := by decide +kernel

theorem relation423 : relation p37 p757 [(p34,p741), (p758,p750)] = true := by decide +kernel

theorem relation426 : relation p304 p759 [(p34,p748), (p760,p750)] = true := by decide +kernel

theorem relation427 : relation p762 p761 [(p763,p757), (p764,p751)] = true := by decide +kernel

theorem relation428 : relation p33 p765 [(p766,p753), (p767,p759)] = true := by decide +kernel

theorem relation430 : relation p37 p769 [(p770,p741)] = true := by decide +kernel

theorem relation431 : relation p304 p771 [(p772,p769), (p773,p724)] = true := by decide +kernel

theorem relation432 : relation p775 p774 [(p34,p771)] = true := by decide +kernel

theorem relation433 : relation p37 p776 [(p777,p736)] = true := by decide +kernel

theorem relation434 : relation p779 p778 [(p780,p776), (p781,p724)] = true := by decide +kernel

theorem relation435 : relation p783 p782 [(p34,p778)] = true := by decide +kernel

theorem relation436 : relation p37 p784 [(p34,p782), (p785,p774)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
