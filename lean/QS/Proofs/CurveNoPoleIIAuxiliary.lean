module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Proofs.CurveNoPoleIIFinitePoint
public import QS.Proofs.CurveNoPoleIIRowSound
public import QS.Data.CurveNoPoleIIDilation
public import QS.Data.CurveNoPoleIIReplayData1
public import QS.Data.CurveNoPoleIIReplayData9
public import QS.Data.CurveNoPoleIIReplayData10
public import QS.Data.CurveNoPoleIIReplayData20
public import QS.Data.CurveNoPoleIIReplayData24

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

private theorem expr35 : numeratorCheck ((ChartCalc.Expr.rat (1)).mul (.var 0)) p30 = true := by decide +kernel

theorem auxiliary35 {x : ℕ → ℂ} (h : Initial x) : eval (normalized weights x) p30 = 0 := by
  let a := scaledPoint weights (x 15)⁻¹ x
  let y := normalized weights x
  obtain ⟨h0,_,h24,hd⟩ := normalized_first h (ws := weights) (by decide +kernel) (by decide +kernel)
  rw [← numerator_value y _ _ expr35]
  change (((1 : ℚ) : ℂ) * y 0) = 0
  norm_num [y,h0,h24]

private theorem expr36 : numeratorCheck ((ChartCalc.Expr.rat (-2)).add ((ChartCalc.Expr.rat (1)).mul (.var 24))) p31 = true := by decide +kernel

theorem auxiliary36 {x : ℕ → ℂ} (h : Initial x) : eval (normalized weights x) p31 = 0 := by
  let a := scaledPoint weights (x 15)⁻¹ x
  let y := normalized weights x
  obtain ⟨h0,_,h24,hd⟩ := normalized_first h (ws := weights) (by decide +kernel) (by decide +kernel)
  rw [← numerator_value y _ _ expr36]
  change ((-2 : ℚ) : ℂ) + (((1 : ℚ) : ℂ) * y 24) = 0
  norm_num [y,h0,h24]

private theorem expr286 : numeratorCheck (((ChartCalc.Expr.rat (-1)).mul (.var 7)).add (((ChartCalc.Expr.rat (1)).mul (.var 23)).mul (.var 48))) p476 = true := by decide +kernel

theorem auxiliary286 {x : ℕ → ℂ} (h : Initial x) : eval (normalized weights x) p476 = 0 := by
  let a := scaledPoint weights (x 15)⁻¹ x
  let y := normalized weights x
  obtain ⟨h0,_,h24,hd⟩ := normalized_first h (ws := weights) (by decide +kernel) (by decide +kernel)
  rw [← numerator_value y _ _ expr286]
  change (((-1 : ℚ) : ℂ) * (a 7)) + ((((1 : ℚ) : ℂ) * (a 23)) * (a 7 / a 23)) = 0
  have hdl : a 23 ≠ 0 := hd
  push_cast
  field_simp [hdl] <;> ring

private theorem expr303 : numeratorCheck (((ChartCalc.Expr.rat (-1)).mul (.var 9)).add (((ChartCalc.Expr.rat (1)).mul (.var 23)).mul (.var 50))) p509 = true := by decide +kernel

theorem auxiliary303 {x : ℕ → ℂ} (h : Initial x) : eval (normalized weights x) p509 = 0 := by
  let a := scaledPoint weights (x 15)⁻¹ x
  let y := normalized weights x
  obtain ⟨h0,_,h24,hd⟩ := normalized_first h (ws := weights) (by decide +kernel) (by decide +kernel)
  rw [← numerator_value y _ _ expr303]
  change (((-1 : ℚ) : ℂ) * (a 9)) + ((((1 : ℚ) : ℂ) * (a 23)) * (a 9 / a 23)) = 0
  have hdl : a 23 ≠ 0 := hd
  push_cast
  field_simp [hdl] <;> ring

private theorem expr314 : numeratorCheck (((ChartCalc.Expr.rat (-1)).mul (.var 10)).add (((ChartCalc.Expr.rat (1)).mul (.var 23)).mul (.var 51))) p530 = true := by decide +kernel

theorem auxiliary314 {x : ℕ → ℂ} (h : Initial x) : eval (normalized weights x) p530 = 0 := by
  let a := scaledPoint weights (x 15)⁻¹ x
  let y := normalized weights x
  obtain ⟨h0,_,h24,hd⟩ := normalized_first h (ws := weights) (by decide +kernel) (by decide +kernel)
  rw [← numerator_value y _ _ expr314]
  change (((-1 : ℚ) : ℂ) * (a 10)) + ((((1 : ℚ) : ℂ) * (a 23)) * (a 10 / a 23)) = 0
  have hdl : a 23 ≠ 0 := hd
  push_cast
  field_simp [hdl] <;> ring

private theorem expr323 : numeratorCheck (((((ChartCalc.Expr.rat (-1)).mul (.var 30)).add ((ChartCalc.Expr.rat (-2)).mul (.var 31))).add ((ChartCalc.Expr.rat (-1)).mul (.var 32))).add ((ChartCalc.Expr.rat (1)).mul (.var 42))) p547 = true := by decide +kernel

theorem auxiliary323 {x : ℕ → ℂ} (h : Initial x) : eval (normalized weights x) p547 = 0 := by
  let a := scaledPoint weights (x 15)⁻¹ x
  let y := normalized weights x
  obtain ⟨h0,_,h24,hd⟩ := normalized_first h (ws := weights) (by decide +kernel) (by decide +kernel)
  rw [← numerator_value y _ _ expr323]
  change (((-1 : ℚ) : ℂ) * (a 30)) + (((-2 : ℚ) : ℂ) * (a 31)) + (((-1 : ℚ) : ℂ) * (a 32)) + (((1 : ℚ) : ℂ) * (a 30 + 2*a 31 + a 32)) = 0
  have hdl : a 23 ≠ 0 := hd
  push_cast
  field_simp [hdl] <;> ring

private theorem expr340 : numeratorCheck (((((ChartCalc.Expr.rat (22)).mul (.var 30)).add ((ChartCalc.Expr.rat (42)).mul (.var 31))).add ((ChartCalc.Expr.rat (20)).mul (.var 32))).add ((ChartCalc.Expr.rat (1)).mul (.var 43))) p578 = true := by decide +kernel

theorem auxiliary340 {x : ℕ → ℂ} (h : Initial x) : eval (normalized weights x) p578 = 0 := by
  let a := scaledPoint weights (x 15)⁻¹ x
  let y := normalized weights x
  obtain ⟨h0,_,h24,hd⟩ := normalized_first h (ws := weights) (by decide +kernel) (by decide +kernel)
  rw [← numerator_value y _ _ expr340]
  change (((22 : ℚ) : ℂ) * (a 30)) + (((42 : ℚ) : ℂ) * (a 31)) + (((20 : ℚ) : ℂ) * (a 32)) + (((1 : ℚ) : ℂ) * (-22*a 30 - 42*a 31 - 20*a 32)) = 0
  have hdl : a 23 ≠ 0 := hd
  push_cast
  field_simp [hdl] <;> ring

private theorem expr452 : numeratorCheck (((((ChartCalc.Expr.rat (-1)).mul (.var 28)).add ((ChartCalc.Expr.rat (-1)).mul (.var 29))).add ((ChartCalc.Expr.rat (1)).mul (.var 45))).add ((ChartCalc.Expr.rat (-2)).mul (.var 48))) p815 = true := by decide +kernel

theorem auxiliary452 {x : ℕ → ℂ} (h : Initial x) : eval (normalized weights x) p815 = 0 := by
  let a := scaledPoint weights (x 15)⁻¹ x
  let y := normalized weights x
  obtain ⟨h0,_,h24,hd⟩ := normalized_first h (ws := weights) (by decide +kernel) (by decide +kernel)
  rw [← numerator_value y _ _ expr452]
  change (((-1 : ℚ) : ℂ) * (a 28)) + (((-1 : ℚ) : ℂ) * (a 29)) + (((1 : ℚ) : ℂ) * (a 28 + a 29 + 2*(a 7 / a 23))) + (((-2 : ℚ) : ℂ) * (a 7 / a 23)) = 0
  have hdl : a 23 ≠ 0 := hd
  push_cast
  field_simp [hdl] <;> ring

private theorem expr458 : numeratorCheck ((((ChartCalc.Expr.rat (-1)).mul (.var 29)).add ((ChartCalc.Expr.rat (1)).mul (.var 46))).add ((ChartCalc.Expr.rat (2)).mul (.var 48))) p824 = true := by decide +kernel

theorem auxiliary458 {x : ℕ → ℂ} (h : Initial x) : eval (normalized weights x) p824 = 0 := by
  let a := scaledPoint weights (x 15)⁻¹ x
  let y := normalized weights x
  obtain ⟨h0,_,h24,hd⟩ := normalized_first h (ws := weights) (by decide +kernel) (by decide +kernel)
  rw [← numerator_value y _ _ expr458]
  change (((-1 : ℚ) : ℂ) * (a 29)) + (((1 : ℚ) : ℂ) * (a 29 - 2*(a 7 / a 23))) + (((2 : ℚ) : ℂ) * (a 7 / a 23)) = 0
  have hdl : a 23 ≠ 0 := hd
  push_cast
  field_simp [hdl] <;> ring

end
end QS.CurveNoPoleIIProof.Replay
