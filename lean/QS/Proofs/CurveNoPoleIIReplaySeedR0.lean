module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Proofs.CurveNoPoleIIFinitePoint
public import QS.Data.CurveNoPoleIIDilation
public import QS.Data.M152CurveIiAlt2SeriesR0Xi
public import QS.Data.CurveNoPoleIIReplayData0

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Check each selected coefficient in its original alphabet, then at x0 = 1.
set_option maxHeartbeats 8000000

private theorem seedCheck19 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesR0Xi.coeff2.num = true ∧ Branch.hasWeight weights (2) Data.M152CurveIiAlt2SeriesR0Xi.coeff2.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesR0Xi.coeff2.num) (negP (shiftP 1 0 p15))) = true := by decide +kernel

theorem seed19 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p15 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesR0Xi.coeff2
    (h.r0 _ (List.mem_of_getElem? (i := 2) rfl)) (by decide +kernel)
    seedCheck19.1 seedCheck19.2.1 hc _ _ (by decide +kernel) seedCheck19.2.2

private theorem seedCheck20 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesR0Xi.coeff3.num = true ∧ Branch.hasWeight weights (3) Data.M152CurveIiAlt2SeriesR0Xi.coeff3.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesR0Xi.coeff3.num) (negP (shiftP 1 0 p16))) = true := by decide +kernel

theorem seed20 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p16 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesR0Xi.coeff3
    (h.r0 _ (List.mem_of_getElem? (i := 3) rfl)) (by decide +kernel)
    seedCheck20.1 seedCheck20.2.1 hc _ _ (by decide +kernel) seedCheck20.2.2

private theorem seedCheck21 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesR0Xi.coeff4.num = true ∧ Branch.hasWeight weights (4) Data.M152CurveIiAlt2SeriesR0Xi.coeff4.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesR0Xi.coeff4.num) (negP (shiftP 1 0 p17))) = true := by decide +kernel

theorem seed21 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p17 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesR0Xi.coeff4
    (h.r0 _ (List.mem_of_getElem? (i := 4) rfl)) (by decide +kernel)
    seedCheck21.1 seedCheck21.2.1 hc _ _ (by decide +kernel) seedCheck21.2.2

private theorem seedCheck22 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesR0Xi.coeff5.num = true ∧ Branch.hasWeight weights (5) Data.M152CurveIiAlt2SeriesR0Xi.coeff5.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesR0Xi.coeff5.num) (negP (shiftP 1 0 p18))) = true := by decide +kernel

theorem seed22 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p18 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesR0Xi.coeff5
    (h.r0 _ (List.mem_of_getElem? (i := 5) rfl)) (by decide +kernel)
    seedCheck22.1 seedCheck22.2.1 hc _ _ (by decide +kernel) seedCheck22.2.2

private theorem seedCheck23 :
    Branch.inScope 37 Data.M152CurveIiAlt2SeriesR0Xi.coeff6.num = true ∧ Branch.hasWeight weights (6) Data.M152CurveIiAlt2SeriesR0Xi.coeff6.num = true ∧
    isNil (addP (Branch.atOne 15 Data.M152CurveIiAlt2SeriesR0Xi.coeff6.num) (negP (shiftP 1 0 p19))) = true := by decide +kernel

theorem seed23 {x : ℕ → ℂ} (h : Initial x) (hc : normalized weights x 15 = 1) :
    eval (normalized weights x) p19 = 0 :=
  normalized_root h Data.M152CurveIiAlt2SeriesR0Xi.coeff6
    (h.r0 _ (List.mem_of_getElem? (i := 6) rfl)) (by decide +kernel)
    seedCheck23.1 seedCheck23.2.1 hc _ _ (by decide +kernel) seedCheck23.2.2

end
end QS.CurveNoPoleIIProof.Replay
