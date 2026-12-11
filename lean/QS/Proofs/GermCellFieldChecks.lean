module

public import QS.Proofs.GermCellPolynomials
public import QS.Data.GermCellField
public import QS.Lib.CertChart
import Mathlib.Tactic.NormNum

/-! Recover the denominator-cleared common acceleration and η velocity from the
frozen field tables. In this alphabet cu, dv and cdη are independent letters. -/

@[expose] public section
namespace QS.GermCell

open ChartCalc TStar
noncomputable section

def sourceLetter (i : Fin 24) : Expr :=
  match i.val with
  | 4 => (.var 4 : Expr).mul (.invVar 1)
  | 5 => (.var 5 : Expr).mul (.invVar 2)
  | 6 => ((.var 6 : Expr).mul (.invVar 1)).mul (.invVar 2)
  | 7 => .invVar 0 | 8 => .invVar 1 | 9 => .invVar 2
  | j => .var j

def tcd : Expr := ((.var 0 : Expr).mul (.var 1)).mul (.var 2)
def bias : ℕ := 1 + 256 + 256^2

def fieldError : Coord → Expr
  | .u => sub (tcd.mul ((sub (Expr.chart sourceLetter (fieldTable .u)) (sourceLetter 6)).add
      ((sourceLetter 4).pow 2))) (termsExpr .var Data.clearA)
  | .v => sub (tcd.mul (((Expr.chart sourceLetter (fieldTable .v)).add (sourceLetter 6)).add
      ((sourceLetter 5).pow 2))) (termsExpr .var Data.clearA)
  | .eta => sub ((tcd.pow 2).mul (Expr.chart sourceLetter (fieldTable .eta))) (termsExpr .var Data.clearE)
  | _ => .rat 0

theorem field_check (i : Coord) : (fieldError i).zeroCheck bias = true := by
  cases i <;> decide +kernel

theorem bias_value {K : Type*} [Field K] (x : ℕ → K) : Cert.mono x bias = x 0 * x 1 * x 2 := by
  rw [Cert.mono_eq_prod_of_lt x (show bias < 256^3 by decide)]
  norm_num [Finset.prod_range_succ, Cert.digit, bias]

end
end QS.GermCell
