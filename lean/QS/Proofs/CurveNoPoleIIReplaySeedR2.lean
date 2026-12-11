module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Proofs.CurveNoPoleIIFinitePoint
public import QS.Data.CurveNoPoleIIDilation
public import QS.Data.M152CurveIiAlt2SeriesR2W21
public import QS.Data.CurveNoPoleIIReplayData0
public import QS.Data.CurveNoPoleIIReplayData1

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Check each selected coefficient in its original alphabet, then at x0 = 1.
set_option maxHeartbeats 8000000

private theorem seedCheck27 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesR2W21.coeff5.num = true ∧ Branch.hasWeight weights (5) Data.M152CurveIiAlt2SeriesR2W21.coeff5.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesR2W21.coeff5.num) (negP (shiftP 1 0 p23))) = true := by decide +kernel

theorem seed27 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p23 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesR2W21.coeff5
    (h.r2 _ (List.mem_of_getElem? (i := 5) rfl)) (by decide +kernel)
    seedCheck27.1 seedCheck27.2.1 hc _ _ (by decide +kernel) seedCheck27.2.2

private theorem seedCheck28 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesR2W21.coeff6.num = true ∧ Branch.hasWeight weights (6) Data.M152CurveIiAlt2SeriesR2W21.coeff6.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesR2W21.coeff6.num) (negP (shiftP 1 0 p24))) = true := by decide +kernel

theorem seed28 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p24 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesR2W21.coeff6
    (h.r2 _ (List.mem_of_getElem? (i := 6) rfl)) (by decide +kernel)
    seedCheck28.1 seedCheck28.2.1 hc _ _ (by decide +kernel) seedCheck28.2.2

end
end QS.CurveNoPoleIIProof.Replay
