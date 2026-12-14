module

import QS.Lib.AngularDetKrylov
import Mathlib.Tactic.Ring

/-! M191 bench: the first factor identity at representation R3 (X155 §1 definitions inlined:
`β = k - η zz`, `a = A χ`, `J = β (1 + η)`, `f = c (1 + η)`, the row (18)), monolithic route. -/

open Matrix QS.AngularDet

theorem direct_R3 {R : Type*} [CommRing R] (k η zz A χ B c S m : R) :
    (shiftedKrylov (fastBlock (k - η * zz) (A * χ) B ((k - η * zz) * (1 + η)))
        (firstRow (k - η * zz) (A * χ) B ((k - η * zz) * (1 + η)) (c * (1 + η)) S m) 3).det =
      -(256 * B ^ 6 * ((k - η * zz) * ((k - η * zz) * (1 + η)) - (A * χ) ^ 2 * B) ^ 5 *
        ((k - η * zz) * B * (c * (1 + η)) ^ 2 * S ^ 2 - (k - η * zz) * (1 + η) * m ^ 2) ^ 2) := by
  simp [shiftedKrylov, fastBlock, firstRow, duRow, pow_succ, vecMul, dotProduct, mul_apply,
    Fin.sum_univ_succ, det_succ_row_zero, Fin.succAbove]
  ring
