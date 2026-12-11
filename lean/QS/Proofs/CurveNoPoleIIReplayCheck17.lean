module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData10
public import QS.Data.CurveNoPoleIIReplayData9
public import QS.Data.CurveNoPoleIIReplayData7
public import QS.Data.CurveNoPoleIIReplayData5

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation317 : relation p37 p535 [(p34,p516), (p536,p530)] = true := by decide +kernel

theorem relation318 : relation p37 p537 [(p34,p518), (p538,p530)] = true := by decide +kernel

theorem relation319 : relation p37 p539 [(p34,p520), (p540,p530)] = true := by decide +kernel

theorem relation320 : relation p37 p541 [(p34,p522), (p542,p530)] = true := by decide +kernel

theorem relation321 : relation p37 p543 [(p34,p526), (p544,p530)] = true := by decide +kernel

theorem relation322 : relation p37 p545 [(p34,p528), (p546,p530)] = true := by decide +kernel

theorem relation324 : relation p37 p548 [(p34,p477), (p329,p547)] = true := by decide +kernel

theorem relation325 : relation p37 p549 [(p34,p479), (p238,p547)] = true := by decide +kernel

theorem relation326 : relation p37 p550 [(p34,p481), (p551,p547)] = true := by decide +kernel

theorem relation327 : relation p37 p552 [(p34,p510), (p553,p547)] = true := by decide +kernel

theorem relation328 : relation p37 p554 [(p34,p531), (p555,p547)] = true := by decide +kernel

theorem relation329 : relation p37 p556 [(p34,p533), (p557,p547)] = true := by decide +kernel

theorem relation330 : relation p37 p558 [(p34,p489), (p559,p547)] = true := by decide +kernel

theorem relation331 : relation p37 p560 [(p34,p535), (p561,p547)] = true := by decide +kernel

theorem relation332 : relation p37 p562 [(p34,p537), (p563,p547)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
