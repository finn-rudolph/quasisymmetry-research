module

public import QS.Lib.ChartExpressions
public import Mathlib.RingTheory.Derivation.Basic
import Mathlib.Tactic.Ring

/-! Formal differentiation of a chart expression with prescribed symbol velocities. -/

@[expose] public section
namespace QS.ChartCalc.Expr

def mulTerm : Expr → Expr → Expr
  | .rat r, b => if r = 0 then .rat 0 else if r = 1 then b else .mul (.rat r) b
  | a, .rat r => if r = 0 then .rat 0 else if r = 1 then a else .mul a (.rat r)
  | a, b => a.mul b

def addTerm : Expr → Expr → Expr
  | .rat r, b => if r = 0 then b else .add (.rat r) b
  | a, .rat r => if r = 0 then a else .add a (.rat r)
  | a, b => a.add b

/-- Constants and zero velocities disappear before subsequent product rules expand. -/
def diff (v : ℕ → Expr) : Expr → Expr
  | .var i => v i
  | .invVar i => mulTerm ((invVar i).pow 2).neg (v i)
  | .rat _ => .rat 0
  | .add a b => addTerm (diff v a) (diff v b)
  | .mul a b => addTerm (mulTerm a (diff v b)) (mulTerm b (diff v a))
  | .neg a => mulTerm (.rat (-1)) (diff v a)
  | .pow a n => mulTerm (mulTerm (.rat n) (a.pow (n-1))) (diff v a)

variable {F : Type*} [Field F] [CharZero F]

private theorem mulTerm_value (x : ℕ → F) (a b : Expr) :
    (mulTerm a b).value x = a.value x * b.value x := by
  unfold mulTerm
  split <;> (try split_ifs) <;> simp_all [value]

private theorem addTerm_value (x : ℕ → F) (a b : Expr) :
    (addTerm a b).value x = a.value x + b.value x := by
  unfold addTerm
  split <;> (try split_ifs) <;> simp_all [value]

theorem diff_value (δ : Derivation ℤ F F) (x : ℕ → F) (v : ℕ → Expr)
    (hv : ∀ i, (v i).value x = δ (x i)) (e : Expr) :
    (diff v e).value x = δ (e.value x) := by
  induction e with
  | var i => exact hv i
  | invVar i => simp [diff, mulTerm_value, value, hv, Derivation.leibniz_inv, smul_eq_mul]
  | rat r =>
    simp [value, diff, Rat.cast_def, Derivation.leibniz_div, δ.map_intCast, δ.map_natCast]
  | add a b ha hb => simp [diff, addTerm_value, value, ha, hb]
  | mul a b ha hb => simp [diff, addTerm_value, mulTerm_value, value, ha, hb, Derivation.leibniz, smul_eq_mul]
  | neg a ha => simp [diff, mulTerm_value, value, ha]
  | pow a n ha => simp [diff, mulTerm_value, value, ha, Derivation.leibniz_pow, smul_eq_mul, nsmul_eq_mul, mul_assoc]

end QS.ChartCalc.Expr
