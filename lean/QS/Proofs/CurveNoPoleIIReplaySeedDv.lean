module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Proofs.CurveNoPoleIIFinitePoint
public import QS.Data.CurveNoPoleIIDilation
public import QS.Data.M152CurveIiAlt2SeriesDv
public import QS.Data.CurveNoPoleIIReplayData0

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Check each selected coefficient in its original alphabet, then at x0 = 1.
set_option maxHeartbeats 8000000

private theorem seedCheck7 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesDv.coeff2.num = true ∧ Branch.hasWeight weights (2) Data.M152CurveIiAlt2SeriesDv.coeff2.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesDv.coeff2.num) (negP (shiftP 1 0 p5))) = true := by decide +kernel

theorem seed7 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p5 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesDv.coeff2
    (h.dv _ (List.mem_of_getElem? (i := 2) rfl)) (by decide +kernel)
    seedCheck7.1 seedCheck7.2.1 hc _ _ (by decide +kernel) seedCheck7.2.2

private theorem seedCheck8 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesDv.coeff3.num = true ∧ Branch.hasWeight weights (3) Data.M152CurveIiAlt2SeriesDv.coeff3.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesDv.coeff3.num) (negP (shiftP 1 0 p6))) = true := by decide +kernel

theorem seed8 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p6 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesDv.coeff3
    (h.dv _ (List.mem_of_getElem? (i := 3) rfl)) (by decide +kernel)
    seedCheck8.1 seedCheck8.2.1 hc _ _ (by decide +kernel) seedCheck8.2.2

private theorem seedCheck9 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesDv.coeff4.num = true ∧ Branch.hasWeight weights (4) Data.M152CurveIiAlt2SeriesDv.coeff4.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesDv.coeff4.num) (negP (shiftP 1 0 p7))) = true := by decide +kernel

theorem seed9 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p7 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesDv.coeff4
    (h.dv _ (List.mem_of_getElem? (i := 4) rfl)) (by decide +kernel)
    seedCheck9.1 seedCheck9.2.1 hc _ _ (by decide +kernel) seedCheck9.2.2

private theorem seedCheck10 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesDv.coeff5.num = true ∧ Branch.hasWeight weights (5) Data.M152CurveIiAlt2SeriesDv.coeff5.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesDv.coeff5.num) (negP (shiftP 1 0 p8))) = true := by decide +kernel

theorem seed10 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p8 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesDv.coeff5
    (h.dv _ (List.mem_of_getElem? (i := 5) rfl)) (by decide +kernel)
    seedCheck10.1 seedCheck10.2.1 hc _ _ (by decide +kernel) seedCheck10.2.2

private theorem seedCheck11 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesDv.coeff6.num = true ∧ Branch.hasWeight weights (6) Data.M152CurveIiAlt2SeriesDv.coeff6.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesDv.coeff6.num) (negP (shiftP 1 0 p9))) = true := by decide +kernel

theorem seed11 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p9 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesDv.coeff6
    (h.dv _ (List.mem_of_getElem? (i := 6) rfl)) (by decide +kernel)
    seedCheck11.1 seedCheck11.2.1 hc _ _ (by decide +kernel) seedCheck11.2.2

end
end QS.CurveNoPoleIIProof.Replay
