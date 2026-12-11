module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Proofs.CurveNoPoleIIFinitePoint
public import QS.Data.CurveNoPoleIIDilation
public import QS.Data.M152CurveIiAlt2SeriesR1W12
public import QS.Data.CurveNoPoleIIReplayData0

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Check each selected coefficient in its original alphabet, then at x0 = 1.
set_option maxHeartbeats 8000000

private theorem seedCheck24 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesR1W12.coeff4.num = true ∧ Branch.hasWeight weights (4) Data.M152CurveIiAlt2SeriesR1W12.coeff4.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesR1W12.coeff4.num) (negP (shiftP 1 0 p20))) = true := by decide +kernel

theorem seed24 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p20 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesR1W12.coeff4
    (h.r1 _ (List.mem_of_getElem? (i := 4) rfl)) (by decide +kernel)
    seedCheck24.1 seedCheck24.2.1 hc _ _ (by decide +kernel) seedCheck24.2.2

private theorem seedCheck25 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesR1W12.coeff5.num = true ∧ Branch.hasWeight weights (5) Data.M152CurveIiAlt2SeriesR1W12.coeff5.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesR1W12.coeff5.num) (negP (shiftP 1 0 p21))) = true := by decide +kernel

theorem seed25 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p21 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesR1W12.coeff5
    (h.r1 _ (List.mem_of_getElem? (i := 5) rfl)) (by decide +kernel)
    seedCheck25.1 seedCheck25.2.1 hc _ _ (by decide +kernel) seedCheck25.2.2

private theorem seedCheck26 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesR1W12.coeff6.num = true ∧ Branch.hasWeight weights (6) Data.M152CurveIiAlt2SeriesR1W12.coeff6.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesR1W12.coeff6.num) (negP (shiftP 1 0 p22))) = true := by decide +kernel

theorem seed26 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p22 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesR1W12.coeff6
    (h.r1 _ (List.mem_of_getElem? (i := 6) rfl)) (by decide +kernel)
    seedCheck26.1 seedCheck26.2.1 hc _ _ (by decide +kernel) seedCheck26.2.2

end
end QS.CurveNoPoleIIProof.Replay
