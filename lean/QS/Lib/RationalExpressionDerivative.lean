module

public import QS.Lib.RationalPolynomialExpression
public import QS.Lib.ChartExpressionDerivative

/-! Differentiation of checked polynomial identities in rational algebras. -/

public section
namespace QS.ChartCalc.Expr
variable {A : Type*} [CommRing A] [Algebra ℚ A]

theorem mulTerm_ringValue (x : ℕ → A) (a b : Expr) :
    (mulTerm a b).ringValue x = a.ringValue x * b.ringValue x := by
  unfold mulTerm
  split <;> (try split_ifs) <;> simp_all [ringValue]

theorem addTerm_ringValue (x : ℕ → A) (a b : Expr) :
    (addTerm a b).ringValue x = a.ringValue x + b.ringValue x := by
  unfold addTerm
  split <;> (try split_ifs) <;> simp_all [ringValue]

theorem diff_ringValue (D : Derivation ℚ A A) (x : ℕ → A) (v : ℕ → Expr)
    (hv : ∀ i, (v i).ringValue x = D (x i)) (e : Expr) :
    (diff v e).ringValue x = D (e.ringValue x) := by
  induction e with
  | var i => exact hv i
  | invVar i => simp [diff,mulTerm_ringValue,ringValue]
  | rat q => simp [diff,ringValue]
  | add a b ha hb => simp [diff,addTerm_ringValue,ringValue,ha,hb]
  | mul a b ha hb =>
    simp [diff,addTerm_ringValue,mulTerm_ringValue,ringValue,ha,hb,Derivation.leibniz,smul_eq_mul]
  | neg a ha => simp [diff,mulTerm_ringValue,ringValue,ha]
  | pow a n ha => simp [diff,mulTerm_ringValue,ringValue,ha,Derivation.leibniz_pow,
      nsmul_eq_mul,smul_eq_mul,mul_assoc]

theorem ringValue_eq_of_check (x : ℕ → A) (a b : Expr)
    (h : (a.add b.neg).ratPolynomial && (a.add b.neg).zeroCheck 0) :
    a.ringValue x = b.ringValue x := by
  have H := Bool.and_eq_true_iff.mp h
  exact sub_eq_zero.mp (by simpa only [sub_eq_add_neg,ringValue] using
    ringValue_zero_of_check x _ H.1 H.2)

end QS.ChartCalc.Expr
