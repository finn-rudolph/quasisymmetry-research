module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Proofs.CurveNoPoleIIFinitePoint
public import QS.Data.CurveNoPoleIIDilation
public import QS.Data.M152CurveIiAlt2SeriesR7H40
public import QS.Data.CurveNoPoleIIReplayData1

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Check each selected coefficient in its original alphabet, then at x0 = 1.
set_option maxHeartbeats 8000000

private theorem seedCheck34 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesR7H40.coeff3.num = true ∧ Branch.hasWeight weights (3) Data.M152CurveIiAlt2SeriesR7H40.coeff3.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesR7H40.coeff3.num) (negP (shiftP 1 0 p29))) = true := by decide +kernel

theorem seed34 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p29 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesR7H40.coeff3
    (h.r7 _ (List.mem_of_getElem? (i := 3) rfl)) (by decide +kernel)
    seedCheck34.1 seedCheck34.2.1 hc _ _ (by decide +kernel) seedCheck34.2.2

end
end QS.CurveNoPoleIIProof.Replay
