module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Proofs.CurveNoPoleIIFinitePoint
public import QS.Data.CurveNoPoleIIDilation
public import QS.Data.M152CurveIiAlt2SeriesR5H22
public import QS.Data.CurveNoPoleIIReplayData1

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Check each selected coefficient in its original alphabet, then at x0 = 1.
set_option maxHeartbeats 8000000

private theorem seedCheck29 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesR5H22.coeff3.num = true ∧ Branch.hasWeight weights (3) Data.M152CurveIiAlt2SeriesR5H22.coeff3.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesR5H22.coeff3.num) (negP (shiftP 1 0 p25))) = true := by decide +kernel

theorem seed29 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p25 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesR5H22.coeff3
    (h.r5 _ (List.mem_of_getElem? (i := 3) rfl)) (by decide +kernel)
    seedCheck29.1 seedCheck29.2.1 hc _ _ (by decide +kernel) seedCheck29.2.2

private theorem seedCheck30 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesR5H22.coeff4.num = true ∧ Branch.hasWeight weights (4) Data.M152CurveIiAlt2SeriesR5H22.coeff4.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesR5H22.coeff4.num) (negP (shiftP 1 0 p26))) = true := by decide +kernel

theorem seed30 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p26 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesR5H22.coeff4
    (h.r5 _ (List.mem_of_getElem? (i := 4) rfl)) (by decide +kernel)
    seedCheck30.1 seedCheck30.2.1 hc _ _ (by decide +kernel) seedCheck30.2.2

private theorem seedCheck31 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesR5H22.coeff5.num = true ∧ Branch.hasWeight weights (5) Data.M152CurveIiAlt2SeriesR5H22.coeff5.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesR5H22.coeff5.num) (negP (shiftP 1 0 p27))) = true := by decide +kernel

theorem seed31 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p27 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesR5H22.coeff5
    (h.r5 _ (List.mem_of_getElem? (i := 5) rfl)) (by decide +kernel)
    seedCheck31.1 seedCheck31.2.1 hc _ _ (by decide +kernel) seedCheck31.2.2

private theorem seedCheck32 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesR5H22.coeff6.num = true ∧ Branch.hasWeight weights (6) Data.M152CurveIiAlt2SeriesR5H22.coeff6.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesR5H22.coeff6.num) (negP (shiftP 1 0 p28))) = true := by decide +kernel

theorem seed32 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p28 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesR5H22.coeff6
    (h.r5 _ (List.mem_of_getElem? (i := 6) rfl)) (by decide +kernel)
    seedCheck32.1 seedCheck32.2.1 hc _ _ (by decide +kernel) seedCheck32.2.2

end
end QS.CurveNoPoleIIProof.Replay
