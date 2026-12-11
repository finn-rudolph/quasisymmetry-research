module

public import QS.Proofs.GermPoleRows
public import QS.Data.GermPoleMiddleZA
public import QS.Data.GermPoleMiddleZB
public import QS.Data.GermPoleMiddleCB
public import QS.Data.GermPoleMiddleDB
import Mathlib.Tactic.IntervalCases

@[expose] public section
namespace QS.GermPole
open ChartCalc
open GermCell (Chart sub)
noncomputable section

def mixedPiece (ch : Chart) (i : ℕ) : Expr :=
  if 22 ≤ i ∧ i < 28 then .var (i-22+64) else piece ch i

def finishPiece (ch : Chart) (i : ℕ) : Expr :=
  if 64 ≤ i then piece ch (i-64+22) else .var i

def middle : Chart → Equation → Expr
  | .Z,.A => Data.middleZA | .Z,.B => Data.middleZB
  | .C,.B => Data.middleCB | .D,.B => Data.middleDB
  | _,_ => .rat 0

def combine (z : ℕ → Expr) (eq : Equation) : Expr :=
  if eq = .A then (Data.sourceR1.substitute z).add (Data.sourceR2.substitute z)
  else sub (Data.sourceR1.substitute z) (Data.sourceR2.substitute z)

def earlyCheck (ch : Chart) (eq : Equation) :=
  (sub (combine (mixedPiece ch) eq) (middle ch eq)).zeroCheck 0

def lateCheck (ch : Chart) (eq : Equation) :=
  (sub ((middle ch eq).substitute (finishPiece ch)) (rowExpr .var (row ch eq))).zeroCheck 0

theorem compose_piece {F : Type*} [Field F] [CharZero F] (x : ℕ → F) (ch : Chart) (i : ℕ) :
    (mixedPiece ch i).value (fun i => (finishPiece ch i).value x) = (piece ch i).value x := by
  by_cases hi : 22 ≤ i ∧ i < 28
  · rw [mixedPiece, if_pos hi]
    change (finishPiece ch (i-22+64)).value x = _
    rw [finishPiece, if_pos (by omega), show i-22+64-64+22=i by omega]
  simp only [mixedPiece, hi, ite_false]
  by_cases hij : i < 28
  · have hi22 : i < 22 := by omega
    interval_cases i <;> cases ch <;> rfl
  · simp [piece,hij,show ¬i<18 by omega,Expr.value]

theorem middle_polynomial (ch : Chart) (eq : Equation) : (middle ch eq).polynomial = true := by
  cases ch <;> cases eq <;> decide +kernel

end
end QS.GermPole
