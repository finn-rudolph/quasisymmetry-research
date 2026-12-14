module

import QS.Lib.AngularDetKrylov
import Mathlib.Tactic.Ring

/-! M191 bench: the first factor identity at representation R2 (atoms `β a B J f S m`, the row (18)),
monolithic route. -/

open Matrix QS.AngularDet

theorem direct_R2 {R : Type*} [CommRing R] (β a B J f S m : R) :
    (shiftedKrylov (fastBlock β a B J) (firstRow β a B J f S m) 3).det =
      -(256 * B ^ 6 * (β * J - a ^ 2 * B) ^ 5 * (β * B * f ^ 2 * S ^ 2 - J * m ^ 2) ^ 2) := by
  simp [shiftedKrylov, fastBlock, firstRow, duRow, pow_succ, vecMul, dotProduct,
    Fin.sum_univ_succ, det_succ_row_zero, Fin.succAbove]
  ring

/-- R3 obtained from a generic-atom proof by instantiation (the representation choice alone). -/
theorem atoms_then_R3 {R : Type*} [CommRing R] (k η zz A χ B c S m : R) :
    (shiftedKrylov (fastBlock (k - η * zz) (A * χ) B ((k - η * zz) * (1 + η)))
        (firstRow (k - η * zz) (A * χ) B ((k - η * zz) * (1 + η)) (c * (1 + η)) S m) 3).det =
      -(256 * B ^ 6 * ((k - η * zz) * ((k - η * zz) * (1 + η)) - (A * χ) ^ 2 * B) ^ 5 *
        ((k - η * zz) * B * (c * (1 + η)) ^ 2 * S ^ 2 - (k - η * zz) * (1 + η) * m ^ 2) ^ 2) :=
  direct_R2 _ _ _ _ _ _ _
