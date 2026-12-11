module

public import QS.Proofs.PositionPoleFaceCheck
import Mathlib.Tactic

/-! Interpretation of the checked homogeneous layers in a square-zero quotient. -/

public section
namespace QS.TStar.PositionPole
open ChartWords ChartCalc PositionPoleData

variable {A : Type*} [CommRing A] [Algebra ℚ A]

theorem ringValue_mon (x : ℕ → A) (y : ℕ → Expr) (l : List ℕ) :
    (monExpr y l).ringValue x = (l.map (fun j => (y j).ringValue x)).prod := by
  induction l with
  | nil => simp [monExpr,Expr.ringValue]
  | cons i l ih => simpa only [monExpr,List.foldr_cons,Expr.ringValue,List.map_cons,List.prod_cons]
      using congrArg ((y i).ringValue x * ·) ih

theorem low_value (x : ℕ → A) (hp : (x 7)^2=0) (i : Fin 6) :
    (lowExpr i).ringValue x =
      scaled (words (tables i)) weights (fun _ => 0) (heights i) 0 (x 7) 1
        (fun j => (inputExpr j).ringValue x) := by
  simp only [lowExpr,Expr.sum_ringValue,List.map_map,Function.comp_def,Expr.ringValue,ringValue_mon,
    scaled,one_pow,mul_one,Fin.ofNat_val_eq_self]
  generalize words (tables i) = ts
  induction ts with
  | nil => rfl
  | cons t ts ih =>
    rcases t with ⟨a,l⟩
    by_cases h : (heights i-weight weights l).toNat ≤ 1
    · simp only [List.filter_cons,decide_eq_true_eq,if_pos h,List.map_cons,List.sum_cons,ih]
    · have k : 2 ≤ (heights i-weight weights l).toNat := by omega
      simp only [List.filter_cons,decide_eq_true_eq,if_neg h,List.map_cons,List.sum_cons,pow_eq_zero_of_le k hp,mul_zero,zero_mul,zero_add,ih]

/-- A ring-valued identity, valid over any rational algebra in which p² vanishes. -/
theorem first_layers (x : ℕ → A) (hp : (x 7)^2=0) (i : Fin 6) :
    scaled (words (tables i)) weights (fun _ => 0) (heights i) 0 (x 7) 1
        (fun j => (inputExpr j).ringValue x) =
      (factorExpr i).ringValue x * (formExpr normalExpr (seed i)).ringValue x := by
  have H := Bool.and_eq_true_iff.mp (face_check i)
  have eq := Expr.ringValue_zero_of_check x _ H.1 H.2
  rw [difference,Expr.ringValue,Expr.ringValue,Expr.ringValue,low_value x hp] at eq
  exact sub_eq_zero.mp (by simpa only [sub_eq_add_neg] using eq)

end QS.TStar.PositionPole
