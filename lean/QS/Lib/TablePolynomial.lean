module

public import QS.Defs.TStarTerms
public import Mathlib.Algebra.Polynomial.AlgebraMap
import Mathlib.Algebra.Polynomial.Coeff
import Mathlib.Tactic.Ring

/-! Reading a frozen sparse numerator as a univariate polynomial in one of its letters. -/

public section
namespace QS.TStar.TermTable

open Polynomial
variable {B E : Type*} [CommRing B] [CommRing E] [Algebra B E]

private def scalarPart (j : Fin 24) (v : Fin 24 → B) (w : ℤ × ℕ) : B :=
  w.1 * (((factors w.2).filter (· != j)).map v).prod

/-- Keep letter `j` as the polynomial variable and evaluate the other letters in `B`. -/
noncomputable def inOneLetter (T : TermTable) (j : Fin 24) (v : Fin 24 → B) : B[X] :=
  (T.chunks.flatten.map fun w => monomial ((factors w.2).count j) (scalarPart j v w)).sum

private theorem word_product (j : Fin 24) (v : Fin 24 → B) (y : Fin 24 → E)
    (h : ∀ i, i ≠ j → algebraMap B E (v i) = y i) (l : List (Fin 24)) :
    algebraMap B E (((l.filter (· != j)).map v).prod) * (y j) ^ l.count j = (l.map y).prod := by
  induction l with
  | nil => simp
  | cons i l ih =>
    by_cases he : i = j
    · subst i
      simp [pow_succ, ← ih, mul_assoc, mul_comm]
    · simp [he, h _ he, ← ih, mul_assoc]

theorem aeval_inOneLetter (T : TermTable) (j : Fin 24) (v : Fin 24 → B) (y : Fin 24 → E)
    (h : ∀ i, i ≠ j → algebraMap B E (v i) = y i) :
    aeval (y j) (inOneLetter T j v) = T.numerator y := by
  simp only [inOneLetter, map_list_sum, List.map_map, Function.comp_def, aeval_monomial,
    scalarPart, map_mul, map_intCast, mul_assoc, word_product j v y h]
  simp [TermTable.numerator, List.map_flatten, List.sum_flatten, List.map_map, Function.comp_def]

/-- The coefficient of degree `n` uses just the words containing exactly `n` copies of `j`. -/
theorem coeff_inOneLetter (T : TermTable) (j : Fin 24) (v : Fin 24 → B) (n : ℕ) :
    (inOneLetter T j v).coeff n =
      ((T.chunks.flatten.filter (fun w => (factors w.2).count j == n)).map
        (fun w => (w.1 : B) * (((factors w.2).filter (· != j)).map v).prod)).sum := by
  rw [inOneLetter, Polynomial.coeff_list_sum_map]
  induction T.chunks.flatten with
  | nil => rfl
  | cons w l ih =>
    simp only [List.map_cons, List.sum_cons, List.filter_cons, ih]
    by_cases hn : (factors w.2).count j = n <;> simp [hn, scalarPart]

end QS.TStar.TermTable
