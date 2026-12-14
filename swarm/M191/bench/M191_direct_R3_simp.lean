module

import QS.Lib.AngularDetKrylov
import Mathlib.Tactic.Ring

/-! M191 bench: the simp stage alone of the monolithic route at R3 (scratch only: ends in sorry). -/

open Matrix QS.AngularDet

theorem direct_R3_simp_only {R : Type*} [CommRing R] (k η zz A χ B c S m : R) :
    (shiftedKrylov (fastBlock (k - η * zz) (A * χ) B ((k - η * zz) * (1 + η)))
        (firstRow (k - η * zz) (A * χ) B ((k - η * zz) * (1 + η)) (c * (1 + η)) S m) 3).det =
      -(256 * B ^ 6 * ((k - η * zz) * ((k - η * zz) * (1 + η)) - (A * χ) ^ 2 * B) ^ 5 *
        ((k - η * zz) * B * (c * (1 + η)) ^ 2 * S ^ 2 - (k - η * zz) * (1 + η) * m ^ 2) ^ 2) := by
  simp [shiftedKrylov, fastBlock, firstRow, duRow, pow_succ, vecMul, dotProduct, mul_apply,
    Fin.sum_univ_succ, det_succ_row_zero, Fin.succAbove]
  sorry
