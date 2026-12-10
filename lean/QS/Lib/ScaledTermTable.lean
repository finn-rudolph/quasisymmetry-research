module

public import QS.Defs.TStarTerms
public import Mathlib.Algebra.Algebra.Rat
import Mathlib.Algebra.BigOperators.Ring.List
import Mathlib.Tactic.Ring

/-! Recognizing a single power of a parameter in a sparse table. A term with zero coefficient
at the chosen point imposes no weight constraint. -/

public section
namespace QS.TStar

variable {F : Type*} [Field F] [Algebra ℚ F]

theorem prod_scaled_symbols (a : Fin 24 → ℚ) (w : Fin 24 → ℤ) {z : F} (hz : z ≠ 0)
    (l : List (Fin 24)) :
    (l.map (fun j => algebraMap ℚ F (a j) * z ^ w j)).prod =
      algebraMap ℚ F (l.map a).prod * z ^ (l.map w).sum := by
  induction l with
  | nil => simp
  | cons j l ih =>
    simp only [List.map_cons,List.prod_cons,List.sum_cons,ih,map_mul,zpow_add₀ hz]
    ring

theorem TermTable.eval_scaled_symbols (T : TermTable) (a : Fin 24 → ℚ) (w : Fin 24 → ℤ)
    {z : F} (hz : z ≠ 0) (n : ℤ)
    (hw : ∀ L ∈ T.chunks, ∀ t ∈ L,
      (t.1 : ℚ) * ((factors t.2).map a).prod = 0 ∨ ((factors t.2).map w).sum = n) :
    T.eval (fun j => algebraMap ℚ F (a j) * z ^ w j) = algebraMap ℚ F (T.eval a) * z ^ n := by
  let C := algebraMap ℚ F
  let q (t : ℤ × ℕ) := (t.1 : ℚ) * ((factors t.2).map a).prod
  let v (t : ℤ × ℕ) := (t.1 : F) * ((factors t.2).map (fun j => C (a j) * z^w j)).prod
  have ht (L) (hL : L ∈ T.chunks) (t) (h : t ∈ L) : v t = C (q t) * z^n := by
    dsimp only [v,q,C]
    rw [prod_scaled_symbols a w hz,← mul_assoc,← map_intCast (algebraMap ℚ F),← map_mul]
    rcases hw L hL t h with hq | hn
    · rw [hq,map_zero,zero_mul,zero_mul]
    · rw [hn]
  have hsum (L) (hL : L ∈ T.chunks) : (L.map v).sum = C (L.map q).sum * z^n := by
    calc (L.map v).sum = (L.map (fun t => C (q t) * z^n)).sum := congrArg List.sum
          (List.map_congr_left (ht L hL))
         _ = _ := by rw [List.sum_map_mul_right, map_list_sum, List.map_map]; rfl
  have hnum : T.numerator (fun j => C (a j) * z^w j) = C (T.numerator a) * z^n := by
    change (T.chunks.map (fun L => (L.map v).sum)).sum =
      C (T.chunks.map (fun L => (L.map q).sum)).sum * z^n
    calc _ = (T.chunks.map fun L => C (L.map q).sum * z^n).sum :=
          congrArg List.sum (List.map_congr_left hsum)
         _ = _ := by rw [List.sum_map_mul_right,map_list_sum,List.map_map]; rfl
  change C T.scale * T.numerator _ = C (T.scale * T.numerator a) * _
  rw [hnum,map_mul,mul_assoc]

end QS.TStar
