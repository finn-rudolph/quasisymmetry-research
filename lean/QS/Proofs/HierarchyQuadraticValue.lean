module

public import QS.Proofs.HierarchyQuadraticAlgebra
public import QS.Defs.Levels
import QS.Lib.CertChart
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Evaluation of the two symbolic degree-two certificates on physical axis jets. -/

public section

namespace QS.Hierarchy.Quadratic

open DirectionalJets ChartCalc

private theorem letters_eq (x : ℕ → ℂ) (h3 : x 3 = (x 1)⁻¹) (h4 : x 4 = (x 2)⁻¹) :
    (fun j => (letters j).value x) = x := by
  funext i
  unfold letters
  split <;> simp_all [Expr.value]

private theorem eval_expr (x : ℕ → ℂ) (h3 : x 3 = (x 1)⁻¹) (h4 : x 4 = (x 2)⁻¹) (e : P) :
    (expr e).value x = e.value x := by
  induction e with
  | coeff => rfl
  | atom i => exact congrFun (letters_eq x h3 h4) i
  | add _ _ ha hb => exact congrArg₂ (· + ·) ha hb
  | mul _ _ ha hb => exact congrArg₂ (· * ·) ha hb
  | neg _ ha => exact congrArg Neg.neg ha

theorem scaled_values (x : ℕ → ℂ) (h3 : x 3 = (x 1)⁻¹) (h4 : x 4 = (x 2)⁻¹)
    (hK : x 1 ≠ 0) (hKb : x 2 ≠ 0) :
    scaled11.value x = jetValue JetRows.C3 JetRows.C3_den x ∧
    scaled02.value x = jetValue JetRows.C3 JetRows.C3_den x := by
  have hB : Cert.mono x bias ≠ 0 := by
    rw [Cert.mono_eq_prod_of_lt x (show bias < 256^3 by decide +kernel)]
    simpa [Finset.prod_range_succ,Cert.digit,bias] using mul_ne_zero hK hKb
  have hraw : rawC3.value x = jetValue JetRows.C3 JetRows.C3_den x := by
    rw [rawC3,Expr.raw_value _ _ _ _ _ (by decide +kernel),letters_eq x h3 h4]
    rfl
  constructor
  · simpa only [Expr.value,eval_expr x h3 h4,hraw,← sub_eq_add_neg,sub_eq_zero] using
      Expr.value_zero_of_check x hB _ check_mixed
  · simpa only [Expr.value,eval_expr x h3 h4,hraw,← sub_eq_add_neg,sub_eq_zero] using
      Expr.value_zero_of_check x hB _ check_pure

end QS.Hierarchy.Quadratic
