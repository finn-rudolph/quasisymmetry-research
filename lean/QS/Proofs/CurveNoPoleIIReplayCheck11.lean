module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData7
public import QS.Data.CurveNoPoleIIReplayData6
public import QS.Data.CurveNoPoleIIReplayData8
public import QS.Data.CurveNoPoleIIReplayData4

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Each cofactor identity multiplies sparse, packed polynomials over the integers.
set_option maxHeartbeats 8000000

theorem relation223 : relation p37 p356 [(p34,p337), (p357,p252)] = true := by decide +kernel

theorem relation224 : relation p37 p358 [(p34,p339), (p359,p252)] = true := by decide +kernel

theorem relation225 : relation p33 p360 [(p34,p275), (p361,p252)] = true := by decide +kernel

theorem relation226 : relation p37 p362 [(p34,p341), (p363,p252)] = true := by decide +kernel

theorem relation227 : relation p37 p364 [(p34,p343), (p365,p252)] = true := by decide +kernel

theorem relation228 : relation p37 p366 [(p34,p345), (p367,p252)] = true := by decide +kernel

theorem relation229 : relation p37 p368 [(p34,p346), (p369,p252)] = true := by decide +kernel

theorem relation230 : relation p37 p370 [(p34,p287), (p371,p252)] = true := by decide +kernel

theorem relation231 : relation p37 p372 [(p315,p348), (p373,p252)] = true := by decide +kernel

theorem relation232 : relation p37 p374 [(p315,p350), (p375,p252)] = true := by decide +kernel

theorem relation233 : relation p37 p376 [(p34,p356), (p161,p353)] = true := by decide +kernel

theorem relation234 : relation p37 p377 [(p34,p358), (p378,p353)] = true := by decide +kernel

theorem relation235 : relation p33 p379 [(p34,p362), (p380,p353)] = true := by decide +kernel

theorem relation236 : relation p37 p381 [(p34,p364), (p382,p353)] = true := by decide +kernel

theorem relation237 : relation p33 p383 [(p34,p366), (p384,p353)] = true := by decide +kernel

end
end QS.CurveNoPoleIIProof.Replay
