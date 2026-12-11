module

public import QS.Lib.NineRowsGenericFibreCompare
public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Algebra.BigOperators.Fin

/-! Cofactor expansion for small matrices of sparse rational polynomials. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open TStar.Grading Cert Cert.Place
noncomputable section

def detProgram {E : Type*} (o : TableOps E) : (n : ℕ) → Matrix (Fin n) (Fin n) E → E
  | 0,_ => o.rat 1
  | n+1,m => o.sum ((List.finRange (n+1)).map fun j => o.mul (o.mul (o.rat ((-1:ℚ)^j.val)) (m 0 j))
    (detProgram o n (m.submatrix Fin.succ j.succAbove)))

theorem detProgram_rep {E A : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    (n : ℕ) {p : Matrix (Fin n) (Fin n) E} {m : Matrix (Fin n) (Fin n) A} (hm : ∀ i j, r.rel (p i j) (m i j)) :
    r.rel (detProgram o n p) m.det := by
  induction n with
  | zero => simpa only [detProgram,Matrix.det_isEmpty,map_one] using r.rat 1
  | succ n ih =>
    rw [Matrix.det_succ_row_zero]
    simp only [detProgram]
    rw [← Fin.sum_ofFn,List.ofFn_eq_map]
    apply r.sum
    intro i _
    exact r.mul (r.mul (by simpa only [map_pow,map_neg,map_one] using r.rat ((-1:ℚ)^i.val)) (hm _ _))
      (ih (fun j k => hm j.succ (i.succAbove k)))

end
end QS.NineRowsGenericFibreProof
