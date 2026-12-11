module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Proofs.CurveNoPoleIIFinitePoint
public import QS.Data.CurveNoPoleIIDilation
public import QS.Data.M152CurveIiAlt2SeriesDa
public import QS.Data.CurveNoPoleIIReplayData0

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Check each selected coefficient in its original alphabet, then at x0 = 1.
set_option maxHeartbeats 8000000

private theorem seedCheck0 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesDa.coeff1.num = true ∧ Branch.hasWeight weights (2) Data.M152CurveIiAlt2SeriesDa.coeff1.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesDa.coeff1.num) (negP (shiftP 1 0 p0))) = true := by decide +kernel

theorem seed0 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p0 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesDa.coeff1
    (h.da _ (List.mem_of_getElem? (i := 1) rfl)) (by decide +kernel)
    seedCheck0.1 seedCheck0.2.1 hc _ _ (by decide +kernel) seedCheck0.2.2

private theorem seedCheck1 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesDa.coeff2.num = true ∧ Branch.hasWeight weights (3) Data.M152CurveIiAlt2SeriesDa.coeff2.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesDa.coeff2.num) (negP (shiftP 1 0 p1))) = true := by decide +kernel

theorem seed1 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p1 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesDa.coeff2
    (h.da _ (List.mem_of_getElem? (i := 2) rfl)) (by decide +kernel)
    seedCheck1.1 seedCheck1.2.1 hc _ _ (by decide +kernel) seedCheck1.2.2

private theorem seedCheck2 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesDa.coeff3.num = true ∧ Branch.hasWeight weights (4) Data.M152CurveIiAlt2SeriesDa.coeff3.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesDa.coeff3.num) (negP (shiftP 1 0 p2))) = true := by decide +kernel

theorem seed2 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p2 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesDa.coeff3
    (h.da _ (List.mem_of_getElem? (i := 3) rfl)) (by decide +kernel)
    seedCheck2.1 seedCheck2.2.1 hc _ _ (by decide +kernel) seedCheck2.2.2

private theorem seedCheck3 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesDa.coeff4.num = true ∧ Branch.hasWeight weights (5) Data.M152CurveIiAlt2SeriesDa.coeff4.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesDa.coeff4.num) (negP (shiftP 1 0 p3))) = true := by decide +kernel

theorem seed3 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p3 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesDa.coeff4
    (h.da _ (List.mem_of_getElem? (i := 4) rfl)) (by decide +kernel)
    seedCheck3.1 seedCheck3.2.1 hc _ _ (by decide +kernel) seedCheck3.2.2

private theorem seedCheck4 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesDa.coeff5.num = true ∧ Branch.hasWeight weights (6) Data.M152CurveIiAlt2SeriesDa.coeff5.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesDa.coeff5.num) (negP (shiftP 1 0 p4))) = true := by decide +kernel

theorem seed4 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p4 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesDa.coeff5
    (h.da _ (List.mem_of_getElem? (i := 5) rfl)) (by decide +kernel)
    seedCheck4.1 seedCheck4.2.1 hc _ _ (by decide +kernel) seedCheck4.2.2

end
end QS.CurveNoPoleIIProof.Replay
