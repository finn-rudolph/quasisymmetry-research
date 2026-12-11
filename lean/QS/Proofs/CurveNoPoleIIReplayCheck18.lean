module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData10
public import QS.Data.CurveNoPoleIIReplayData9
public import QS.Data.CurveNoPoleIIReplayData5
public import QS.Data.CurveNoPoleIIReplayData6

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation333 : relation p37 p564 [(p34,p539), (p565,p547)] = true := by decide +kernel

theorem relation334 : relation p37 p566 [(p34,p541), (p567,p547)] = true := by decide +kernel

theorem relation335 : relation p37 p568 [(p34,p499), (p569,p547)] = true := by decide +kernel

theorem relation336 : relation p37 p570 [(p34,p524), (p571,p547)] = true := by decide +kernel

theorem relation337 : relation p37 p572 [(p34,p543), (p573,p547)] = true := by decide +kernel

theorem relation338 : relation p37 p574 [(p34,p545), (p575,p547)] = true := by decide +kernel

theorem relation339 : relation p37 p576 [(p34,p507), (p577,p547)] = true := by decide +kernel

theorem relation341 : relation p37 p579 [(p580,p549), (p208,p578)] = true := by decide +kernel

theorem relation342 : relation p37 p581 [(p582,p550), (p583,p578)] = true := by decide +kernel

theorem relation343 : relation p37 p584 [(p582,p552), (p585,p578)] = true := by decide +kernel

theorem relation344 : relation p37 p586 [(p582,p554), (p587,p578)] = true := by decide +kernel

theorem relation345 : relation p37 p588 [(p582,p556), (p589,p578)] = true := by decide +kernel

theorem relation346 : relation p37 p590 [(p580,p558), (p591,p578)] = true := by decide +kernel

theorem relation347 : relation p37 p592 [(p268,p560), (p593,p578)] = true := by decide +kernel

theorem relation348 : relation p37 p594 [(p580,p562), (p595,p578)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
