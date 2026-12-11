module

public import QS.Proofs.PositionPoleLineCheck
import Mathlib.Tactic

/-! Interpretation of the seven derivative and remainder identities. -/

public section
namespace QS.TStar.PositionPole.Lines
open ChartCalc PositionPoleData

variable {F : Type*} [Field F] [CharZero F] (D : Derivation ℚ F F)
    (r l m e : F) (sys : ResidueSystem D r l m e)

private theorem rv_value (j : ℕ) :
    (rv j).ringValue (residueValues r l m e) = residueValues r l m e j := by
  rcases j with _|_j <;> first | rfl | skip
  rcases _j with _|_j <;> first | rfl | skip
  rcases _j with _|_j <;> first | rfl | skip
  rcases _j with _|_j <;> first | rfl | skip
  change algebraMap ℚ F 0 = 0
  exact map_zero _

theorem p_value (i : Fin 6) :
    (p i).ringValue (residueValues r l m e) = residueRow i r l m e := by
  rw [p,formExpr_apply,funext (rv_value r l m e)]
  rfl

include sys in
theorem vec_value (j : ℕ) :
    (vec j).ringValue (residueValues r l m e) = D (residueValues r l m e j) := by
  rcases j with _|_j
  · simpa [vec,rv,minus,halfOf,residueValues,Expr.ringValue,sub_eq_add_neg,div_eq_mul_inv,mul_comm] using sys.dr.symm
  rcases _j with _|_j
  · simpa [vec,rv,K,halfOf,residueValues,Expr.ringValue,residueSpeed,sub_eq_add_neg,div_eq_mul_inv,mul_comm] using sys.dl.symm
  rcases _j with _|_j
  · simpa [vec,rv,minus,K,halfOf,residueValues,Expr.ringValue,residueSpeed,sub_eq_add_neg,div_eq_mul_inv,mul_comm] using sys.dm.symm
  rcases _j with _|_j
  · simpa [vec,rv,minus,K,halfOf,residueValues,Expr.ringValue,residueSpeed,sub_eq_add_neg,div_eq_mul_inv,mul_comm,mul_assoc] using sys.de.symm
  · simp [vec,residueValues,Expr.ringValue]

include sys in
theorem linear_remainders (i : Fin 7)
    (hl : i=1 ∨ i=2 ∨ l≠0) : (lin i).ringValue (residueValues r l m e) = 0 := by
  let x := residueValues r l m e
  have p0 : (p 3).ringValue x = 0 := (p_value r l m e _).trans (sys.rows 0)
  have p1 : (p 4).ringValue x = 0 := (p_value r l m e _).trans (sys.rows 1)
  have p2 : (p 5).ringValue x = 0 := (p_value r l m e _).trans (sys.rows 2)
  have eq (j : Fin 7) := Expr.ringValue_eq_of_check x _ _ (reduction_check j)
  have vv := vec_value D r l m e sys
  have diff (a : Expr) : (a.diff vec).ringValue x = D (a.ringValue x) := Expr.diff_ringValue D _ _ vv a
  have first (hn : l ≠ 0) : (lin 0).ringValue x = 0 := by
    have h := eq 0
    change (minus (p 4) (p 5)).ringValue x =
      (((fromForm division 0).mul (p 3)).add ((rv 1).mul (lin 0))).ringValue x at h
    simp only [minus,Expr.ringValue,p0,p1,p2,neg_zero,add_zero,mul_zero,zero_add] at h
    exact (mul_eq_zero.mp h.symm).resolve_left (by exact hn)
  have hb : (before i).ringValue x = 0 := by
    fin_cases i <;> simp only [Fin.isValue,Fin.mk_one,Fin.mk_zero,Fin.reduceEq, false_or,
      true_or,or_true] at hl <;> simp [before,minus,Expr.ringValue,diff,p0,p1,p2]
    all_goals
      have hn : l≠0 := (hl.resolve_left (by decide)).resolve_left (by decide)
      simp [first hn]
  have H := (eq i).symm.trans hb
  by_cases ih : i=0
  · subst i
    exact first (by simpa using hl)
  · simpa only [after,if_neg ih,Expr.ringValue,p0,mul_zero,zero_add] using H

end QS.TStar.PositionPole.Lines
