module

public import QS.Proofs.TypeIIFractionalCoefficient
import Mathlib.Tactic

/-! Nonintegral exponents in the curvature parameter are nonresonant. -/

public section
namespace QS.TStar.TypeIIJets

open ChartWords ChartCalc ChartCalc.QuadraticJet PowerSeries

/-- Right side for the coefficient r times the variation. The speed variation
contributes m times the leading letter, by the product rule on the left. -/
@[expose] def indicial (i : Fin 7) : Expr :=
  let j : Fin 24 := ⟨i,i.isLt.trans (by decide)⟩
  let m := Expr.rat (weightOf j)
  let a := alphabet j
  plus (faceLinear (words (fieldTable (coordOf i))) (height i))
    (times m (plus a.c1 (times a.c0 (.var 12))))

private def linearForm (i : Fin 7) : Expr :=
  let c := Expr.var 0
  let d := Expr.var 2
  let a := Expr.var 4
  let u := Expr.var 6
  let v := Expr.var 8
  let e := Expr.var 10
  let w := Expr.var 12
  let half := times (.rat (1/2))
  let mid := plus (plus c d) (plus (times (.rat (-2)) a) w.neg)
  match i.val with
  | 0 => half (plus (plus c.neg d.neg) (plus a w))
  | 1 => plus (plus c d.neg) (half (plus u w))
  | 2 => plus (plus d c.neg) (half (plus v w))
  | 3 => a
  | 4 => plus (plus mid (half (plus (times (.rat 5) u) v.neg))) e
  | 5 => plus (plus mid (half (plus (times (.rat 5) v) u.neg))) e.neg
  | _ => plus (times (.rat 2) (plus d c.neg)) (plus (plus u v.neg) (times (.rat 3) e))

private theorem indicial_check (i : Fin 7) :
    (plus (indicial i) (linearForm i).neg).zeroCheck 0 := by
  fin_cases i <;> decide +kernel

variable {K : Type*} [Field K] [CharZero K]

theorem indicial_nonresonance (x : ℕ → K) (r : K)
    (h1 : r ≠ 1) (h2 : r ≠ 2) (h3 : r ≠ 3) (h4 : r ≠ 4)
    (he : ∀ i : Fin 7, r*((alphabet ⟨i,i.isLt.trans (by decide)⟩).c1.value x) =
       (indicial i).value x) :
    x 0 = 0 ∧ x 2 = 0 ∧ x 4 = 0 ∧ x 6 = 0 ∧ x 8 = 0 ∧ x 10 = 0 ∧ x 12 = 0 := by
  have H (i : Fin 7) := Expr.value_zero_of_check x (B := 0) (by simp [Cert.mono_zero]) _ (indicial_check i)
  have F (i : Fin 7) : r*((alphabet ⟨i,i.isLt.trans (by decide)⟩).c1.value x) = (linearForm i).value x := by
    have h := H i
    simp only [plus_value,Expr.value] at h
    linear_combination he i + h
  have ht := F 0
  have hc := F 1
  have hd := F 2
  have ha := F 3
  have hu := F 4
  have hv := F 5
  have hη := F 6
  norm_num [alphabet,regularJet,Jet.constant,linearForm,Expr.value,plus_value,times_value]
    at ht hc hd ha hu hv hη
  have a0 : x 4 = 0 := by
    apply (mul_eq_zero.mp (show (r-1)*x 4=0 by linear_combination ha)).resolve_left (sub_ne_zero.mpr h1)
  rw [a0] at ht hu hv
  have sumU : x 6 + x 8 = 0 := by
    apply (mul_eq_zero.mp (show (r-2)*(x 6+x 8)=0 by linear_combination hu + hv - 2*ht)).resolve_left (sub_ne_zero.mpr h2)
  have sumC : x 0 + x 2 = 0 := by
    apply (mul_eq_zero.mp (show (r-1)*(x 0+x 2)=0 by linear_combination hc + hd + ht + sumU/2)).resolve_left (sub_ne_zero.mpr h1)
  have w0 : x 12 = 0 := by linear_combination sumC + ht
  have diffC : (r-2)*(x 0-x 2)=(x 6-x 8)/2 := by linear_combination hc - hd
  have diffU : (r-3)*(x 6-x 8)=2*x 10 := by linear_combination hu - hv
  have diffE : (r-3)*x 10= -2*(x 0-x 2)+(x 6-x 8) := by linear_combination hη
  have C0 : x 0-x 2=0 := by
    apply (mul_eq_zero.mp (show ((r-1)*(r-3)*(r-4))*(x 0-x 2)=0 by
      linear_combination ((r-3)^2-2)*diffC + (r-3)/2*diffU + diffE)).resolve_left
      (mul_ne_zero (mul_ne_zero (sub_ne_zero.mpr h1) (sub_ne_zero.mpr h3)) (sub_ne_zero.mpr h4))
  rw [C0,mul_zero] at diffC
  have U0 : x 6-x 8=0 := by linear_combination -2*diffC
  rw [U0,mul_zero] at diffU
  refine ⟨?_,?_,a0,?_,?_,?_,w0⟩ <;> first
    | linear_combination (C0+sumC)/2
    | linear_combination (sumC-C0)/2
    | linear_combination (U0+sumU)/2
    | linear_combination (sumU-U0)/2
    | linear_combination -diffU/2

end QS.TStar.TypeIIJets
