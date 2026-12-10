module

public import QS.Data.RegularWallMinor
public import QS.Lib.RegularPlaceResidue
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

/-! X83's wall minor at a transcendental centre. Only the polynomial determinant
is specialized to 2. The specialization is checked by an integer matrix product. -/

public section
namespace QS.TStar.WallMinor

@[expose] def matrix {R : Type*} [CommRing R] (x : R) : Matrix (Fin 9) (Fin 9) R :=
  fun i j => (coeffs i j).foldr (fun (c : ℤ) a => (c : R) + x*a) 0

theorem map_matrix {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (x : R) :
    f.mapMatrix (matrix x) = matrix (f x) := by
  ext i j
  change f ((coeffs i j).foldr _ _) = (coeffs i j).foldr _ _
  induction coeffs i j with
  | nil => exact map_zero _
  | cons c cs ih => simp only [List.foldr_cons,map_add,map_intCast,map_mul,ih]

private theorem left_times_value : left * matrix (2 : ℤ) = denominator • (1 : Matrix (Fin 9) (Fin 9) ℤ) := by
  decide +kernel

private theorem specialized_det_ne : (matrix (2 : ℤ)).det ≠ 0 := by
  intro hz
  have h := congrArg Matrix.det left_times_value
  rw [Matrix.det_mul,hz,mul_zero] at h
  change (0 : ℤ) = (denominator • (1 : Matrix (Fin 9) (Fin 9) ℤ)).det at h
  -- Express the integer scalar action as a diagonal scalar over the coefficient ring.
  rw [Matrix.det_smul,Matrix.det_one,mul_one] at h
  norm_num [denominator, Fintype.card_fin] at h

/-- For any complex rescaling of x by a nonzero constant the determinant is a unit. -/
theorem determinant_unit {F : Type} [Field F] [Algebra ℂ F] {ν : AddValuation F (WithTop ℤ)}
    {x : F} (hx : ResidueIndep ν ![x]) (a : ℂ) (ha : a ≠ 0) :
    ν (matrix (algebraMap ℂ F a * x)).det = 0 := by
  let q : Polynomial ℂ := (matrix (Polynomial.C a * Polynomial.X)).det
  have evalq {E : Type} [Field E] [Algebra ℂ E] (y : E) :
      Polynomial.aeval y q = (matrix (algebraMap ℂ E a * y)).det := by
    change (Polynomial.aeval y).toRingHom (matrix _).det = _
    rw [RingHom.map_det,map_matrix]
    simp
  have hq : q ≠ 0 := by
    intro h
    have H := evalq (2/a : ℂ)
    rw [h,map_zero,Algebra.algebraMap_self_apply] at H
    rw [show a * (2/a) = 2 by field_simp] at H
    have H₂ := (Int.castRingHom ℂ).map_det (matrix (2 : ℤ))
    rw [map_matrix] at H₂
    norm_num at H₂
    exact specialized_det_ne (by exact_mod_cast H₂.trans H.symm)
  simpa only [evalq] using hx.val_aeval q hq

end QS.TStar.WallMinor
