module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Proofs.CurveNoPoleIIFinitePoint
public import QS.Data.CurveNoPoleIIDilation
public import QS.Data.M152CurveIiAlt2SeriesDe
public import QS.Data.CurveNoPoleIIReplayData0

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Check each selected coefficient in its original alphabet, then at x0 = 1.
set_option maxHeartbeats 8000000

private theorem seedCheck13 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesDe.coeff2.num = true ∧ Branch.hasWeight weights (2) Data.M152CurveIiAlt2SeriesDe.coeff2.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesDe.coeff2.num) (negP (shiftP 1 0 p10))) = true := by decide +kernel

theorem seed13 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p10 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesDe.coeff2
    (h.de _ (List.mem_of_getElem? (i := 2) rfl)) (by decide +kernel)
    seedCheck13.1 seedCheck13.2.1 hc _ _ (by decide +kernel) seedCheck13.2.2

private theorem seedCheck14 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesDe.coeff3.num = true ∧ Branch.hasWeight weights (3) Data.M152CurveIiAlt2SeriesDe.coeff3.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesDe.coeff3.num) (negP (shiftP 1 0 p11))) = true := by decide +kernel

theorem seed14 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p11 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesDe.coeff3
    (h.de _ (List.mem_of_getElem? (i := 3) rfl)) (by decide +kernel)
    seedCheck14.1 seedCheck14.2.1 hc _ _ (by decide +kernel) seedCheck14.2.2

private theorem seedCheck15 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesDe.coeff4.num = true ∧ Branch.hasWeight weights (4) Data.M152CurveIiAlt2SeriesDe.coeff4.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesDe.coeff4.num) (negP (shiftP 1 0 p12))) = true := by decide +kernel

theorem seed15 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p12 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesDe.coeff4
    (h.de _ (List.mem_of_getElem? (i := 4) rfl)) (by decide +kernel)
    seedCheck15.1 seedCheck15.2.1 hc _ _ (by decide +kernel) seedCheck15.2.2

private theorem seedCheck16 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesDe.coeff5.num = true ∧ Branch.hasWeight weights (5) Data.M152CurveIiAlt2SeriesDe.coeff5.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesDe.coeff5.num) (negP (shiftP 1 0 p13))) = true := by decide +kernel

theorem seed16 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p13 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesDe.coeff5
    (h.de _ (List.mem_of_getElem? (i := 5) rfl)) (by decide +kernel)
    seedCheck16.1 seedCheck16.2.1 hc _ _ (by decide +kernel) seedCheck16.2.2

private theorem seedCheck17 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesDe.coeff6.num = true ∧ Branch.hasWeight weights (6) Data.M152CurveIiAlt2SeriesDe.coeff6.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesDe.coeff6.num) (negP (shiftP 1 0 p14))) = true := by decide +kernel

theorem seed17 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p14 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesDe.coeff6
    (h.de _ (List.mem_of_getElem? (i := 6) rfl)) (by decide +kernel)
    seedCheck17.1 seedCheck17.2.1 hc _ _ (by decide +kernel) seedCheck17.2.2

end
end QS.CurveNoPoleIIProof.Replay
