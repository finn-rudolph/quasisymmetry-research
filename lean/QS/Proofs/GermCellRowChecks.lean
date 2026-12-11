module

public import QS.Proofs.GermCellPolynomials
public import QS.Data.GermCellField
public import QS.Data.GermCellZS
public import QS.Data.GermCellZF
public import QS.Data.GermCellZG
public import QS.Data.GermCellCF
public import QS.Data.GermCellCG
public import QS.Data.GermCellDF
public import QS.Data.GermCellDG

/-! Reconstruct every grouped polynomial from the closed-form chart residual.
The slope residual is used only in the spin chart. -/

@[expose] public section
namespace QS.GermCell
open ChartCalc Data
noncomputable section

def row : Chart → Equation → Row
  | .Z, .S => rowZS | .Z, .F => rowZF | .Z, .G => rowZG
  | .C, .F => rowCF | .C, .G => rowCG
  | .D, .F => rowDF | .D, .G => rowDG
  | _, .S => []

def Used (ch : Chart) (eq : Equation) : Prop := eq ≠ .S ∨ ch = .Z

set_option maxRecDepth 16384 in
-- Normalize the full sparse residual polynomial, up to 718 monomials.
set_option maxHeartbeats 8000000 in
theorem row_check (ch : Chart) (eq : Equation) (h : Used ch eq) :
    (sub (residual clearA clearE ch eq) (rowExpr .var (row ch eq))).zeroCheck 0 = true := by
  cases ch <;> cases eq <;> simp [Used] at h <;> decide +kernel

theorem row_identity {F : Type*} [Field F] [CharZero F] (x : ℕ → F)
    (ch : Chart) (eq : Equation) (h : Used ch eq) :
    (residual clearA clearE ch eq).value x = rowValue x (row ch eq) := by
  have he := Expr.value_zero_of_check x (by simp [Cert.mono_zero]) _ (row_check ch eq h)
  simpa only [sub, Expr.value, rowExpr_value, add_neg_eq_zero] using he

end
end QS.GermCell
