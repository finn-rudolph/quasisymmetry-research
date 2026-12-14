module

public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
public import Mathlib.Algebra.Polynomial.Degree.Defs
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.Polynomial.Degree.Operations
import Mathlib.Algebra.Polynomial.Coeff

/-!
# Weighted leading coefficient of a determinant (M197)

If `natDegree (A i j) ≤ r i + c j` for all entries of a square polynomial matrix, then
`natDegree (det A) ≤ ∑ r + ∑ c`, and the coefficient of `det A` in that degree is the determinant of the
matrix of the coefficients `coeff (A i j) (r i + c j)` (the weighted leading parts). This is the degree
count of a determinant by row and column weights (the tropical bound when the weights are optimal); it
needs no cancellation argument, and gives the top coefficient from the leading coefficients alone.
Nothing here is specific to X155.
-/

public section

namespace QS.AngularEight

open Polynomial Matrix Finset

variable {R : Type*} [CommRing R]

/-- The coefficient of a product at the sum of individual degree bounds. -/
theorem coeff_prod_of_natDegree_le_weights {ι : Type*} (s : Finset ι) (f : ι → R[X]) (d : ι → ℕ)
    (h : ∀ i ∈ s, (f i).natDegree ≤ d i) :
    (∏ i ∈ s, f i).coeff (∑ i ∈ s, d i) = ∏ i ∈ s, (f i).coeff (d i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [prod_insert ha, sum_insert ha, prod_insert ha,
      coeff_mul_add_eq_of_natDegree_le (h a (mem_insert_self a s))
        ((natDegree_prod_le _ _).trans (sum_le_sum fun i hi => h i (mem_insert_of_mem hi))),
      ih fun i hi => h i (mem_insert_of_mem hi)]

variable {n : Type*} [Fintype n] [DecidableEq n]

/-- **Weighted degree bound** of a determinant. -/
theorem natDegree_det_le_of_weights (A : Matrix n n R[X]) (r c : n → ℕ)
    (h : ∀ i j, (A i j).natDegree ≤ r i + c j) : A.det.natDegree ≤ ∑ i, r i + ∑ j, c j := by
  rw [det_apply]
  refine natDegree_sum_le_of_forall_le _ _ fun σ _ => ?_
  calc natDegree (Equiv.Perm.sign σ • ∏ i, A (σ i) i) ≤ natDegree (∏ i, A (σ i) i) := by
        rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with sg | sg
        · rw [sg, one_smul]
        · rw [sg, Units.neg_smul, one_smul, natDegree_neg]
    _ ≤ ∑ i, (A (σ i) i).natDegree := natDegree_prod_le _ _
    _ ≤ ∑ i, (r (σ i) + c i) := sum_le_sum fun i _ => h _ _
    _ = ∑ i, r i + ∑ j, c j := by rw [sum_add_distrib, Equiv.sum_comp σ r]

/-- **Weighted leading coefficient** of a determinant: the determinant of the weighted leading parts. -/
theorem coeff_det_of_weights (A : Matrix n n R[X]) (r c : n → ℕ)
    (h : ∀ i j, (A i j).natDegree ≤ r i + c j) :
    A.det.coeff (∑ i, r i + ∑ j, c j) = (Matrix.of fun i j => (A i j).coeff (r i + c j)).det := by
  rw [det_apply, finsetSum_coeff, det_apply]
  refine sum_congr rfl fun σ _ => ?_
  have hsum : ∑ i, r i + ∑ j, c j = ∑ i, (r (σ i) + c i) := by
    rw [sum_add_distrib, Equiv.sum_comp σ r]
  have hprod : (∏ i, A (σ i) i).coeff (∑ i, r i + ∑ j, c j) =
      ∏ i, (Matrix.of fun i j => (A i j).coeff (r i + c j)) (σ i) i := by
    rw [hsum, coeff_prod_of_natDegree_le_weights _ _ _ fun i _ => h _ _]
    rfl
  rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with sg | sg
  · rw [sg, one_smul, one_smul, hprod]
  · rw [sg, Units.neg_smul, one_smul, coeff_neg, Units.neg_smul, one_smul, hprod]

end QS.AngularEight
