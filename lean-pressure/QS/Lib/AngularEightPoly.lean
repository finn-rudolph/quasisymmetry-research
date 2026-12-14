module

public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic.Ring

/-!
# A verified kernel evaluator for determinants of small integer polynomial matrices (M197)

Dense integer polynomials `IPoly := List ℤ` (coefficients from degree `0` upwards) with addition, negation,
multiplication and a trailing-zero-insensitive comparison, all reducible by the kernel (`decide +kernel`).
`evalI x p` is the value at an element `x` of any commutative ring, so `evalI X` lands in `R[X]` and
`evalI (c : ℚ)` is evaluation at a point. `detI n A` is the Laplace expansion along the first row, and
`evalI_detI` proves that it computes `Matrix.det` of the evaluated matrix: the link from a checked
computation to the determinant of the actual input. Nothing here is specific to X155.
-/

@[expose] public section

namespace QS.AngularEight

open Finset

/-- A dense integer polynomial: the coefficient list, lowest degree first. -/
abbrev IPoly := List ℤ

/-- Sum of dense polynomials. -/
def addI : IPoly → IPoly → IPoly
  | [], q => q
  | a :: p, [] => a :: p
  | a :: p, b :: q => (a + b) :: addI p q

/-- Negation. -/
def negI (p : IPoly) : IPoly := p.map fun a => -a

/-- Multiplication by an integer. -/
def smulI (c : ℤ) (p : IPoly) : IPoly := p.map fun a => c * a

/-- Product of dense polynomials (schoolbook, by the first factor). -/
def mulI : IPoly → IPoly → IPoly
  | [], _ => []
  | a :: p, q => addI (smulI a q) (0 :: mulI p q)

/-- Equality of the polynomials (not of the lists): trailing zeros are ignored. -/
def eqI : IPoly → IPoly → Bool
  | [], q => q.all fun b => b == 0
  | a :: p, [] => (a == 0) && p.all fun b => b == 0
  | a :: p, b :: q => (a == b) && eqI p q

section Eval

variable {R : Type*} [CommRing R] (x : R)

/-- The value of a dense polynomial at `x` (Horner form). -/
def evalI : IPoly → R
  | [] => 0
  | a :: p => (a : R) + x * evalI p

@[simp] theorem evalI_nil : evalI x [] = 0 := rfl

@[simp] theorem evalI_cons (a : ℤ) (p : IPoly) : evalI x (a :: p) = (a : R) + x * evalI x p := rfl

theorem evalI_addI : ∀ p q : IPoly, evalI x (addI p q) = evalI x p + evalI x q
  | [], q => by simp [addI]
  | a :: p, [] => by simp [addI]
  | a :: p, b :: q => by simp only [addI, evalI_cons, evalI_addI p q, Int.cast_add]; ring

theorem evalI_negI : ∀ p : IPoly, evalI x (negI p) = -evalI x p
  | [] => by simp [negI]
  | a :: p => by
    have := evalI_negI p
    simp only [negI] at this ⊢
    simp only [List.map_cons, evalI_cons, this, Int.cast_neg]; ring

theorem evalI_smulI (c : ℤ) : ∀ p : IPoly, evalI x (smulI c p) = c * evalI x p
  | [] => by simp [smulI]
  | a :: p => by
    have := evalI_smulI c p
    simp only [smulI] at this ⊢
    simp only [List.map_cons, evalI_cons, this, Int.cast_mul]; ring

theorem evalI_mulI : ∀ p q : IPoly, evalI x (mulI p q) = evalI x p * evalI x q
  | [], q => by simp [mulI]
  | a :: p, q => by
    simp only [mulI, evalI_addI, evalI_smulI, evalI_cons, evalI_mulI p q, Int.cast_zero]; ring

theorem allZero_eval {q : IPoly} (h : (q.all fun b => b == 0) = true) : evalI x q = 0 := by
  induction q with
  | nil => rfl
  | cons b q ih =>
    simp only [List.all_cons, Bool.and_eq_true, beq_iff_eq] at h
    simp [h.1, ih h.2]

theorem evalI_eq_of_eqI : ∀ p q : IPoly, eqI p q = true → evalI x p = evalI x q
  | [], q, h => (allZero_eval x h).symm
  | a :: p, [], h => by
    simp only [eqI, Bool.and_eq_true, beq_iff_eq] at h
    have h2 : (p.all fun b => b == 0) = true := h.2
    simp [h.1, allZero_eval x h2]
  | a :: p, b :: q, h => by
    simp only [eqI, Bool.and_eq_true, beq_iff_eq] at h
    simp [h.1, evalI_eq_of_eqI p q h.2]

end Eval

/-! ## The Laplace evaluator -/

/-- `∑ j : Fin n, (-1)^j f j`, computably. -/
def altSum : (n : ℕ) → (Fin n → IPoly) → IPoly
  | 0, _ => []
  | n + 1, f => addI (f 0) (negI (altSum n fun j => f j.succ))

/-- The determinant by Laplace expansion along the first row, computably. -/
def detI : (n : ℕ) → (Fin n → Fin n → IPoly) → IPoly
  | 0, _ => [1]
  | n + 1, A => altSum (n + 1) fun j => mulI (A 0 j) (detI n fun i k => A i.succ (j.succAbove k))

section Det

variable {R : Type*} [CommRing R] (x : R)

theorem evalI_altSum : ∀ (n : ℕ) (f : Fin n → IPoly),
    evalI x (altSum n f) = ∑ j : Fin n, (-1 : R) ^ (j : ℕ) * evalI x (f j)
  | 0, f => by simp [altSum]
  | n + 1, f => by
    rw [altSum, evalI_addI, evalI_negI, evalI_altSum n, Fin.sum_univ_succ]
    simp only [Fin.val_zero, pow_zero, one_mul, Fin.val_succ, pow_succ, mul_neg_one, neg_mul,
      sum_neg_distrib]

/-- **Soundness of the evaluator:** `detI` computes the determinant of the evaluated matrix. -/
theorem evalI_detI : ∀ (n : ℕ) (A : Fin n → Fin n → IPoly),
    evalI x (detI n A) = (Matrix.of fun i j => evalI x (A i j)).det
  | 0, A => by simp [detI]
  | n + 1, A => by
    rw [detI, evalI_altSum, Matrix.det_succ_row_zero]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [evalI_mulI, evalI_detI n, mul_assoc]
    rfl

/-- The checked form: if `detI` agrees with a claimed list `d`, the determinant is `evalI x d`. -/
theorem det_eq_of_eqI {n : ℕ} (A : Fin n → Fin n → IPoly) (d : IPoly) (h : eqI (detI n A) d = true) :
    (Matrix.of fun i j => evalI x (A i j)).det = evalI x d := by
  rw [← evalI_detI, evalI_eq_of_eqI x _ _ h]

end Det

end QS.AngularEight
