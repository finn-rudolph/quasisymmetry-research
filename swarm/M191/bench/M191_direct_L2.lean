module

import QS.Lib.AngularDetKrylov
import Mathlib.Tactic.Ring

/-! M191 bench: monolithic route at ladder level L2 (`a = A χ`, `J = β (1 + η)`; swarm/M191/gen/ladder.py). -/

open Matrix QS.AngularDet

theorem direct_L2 {R : Type*} [CommRing R] (β A χ B η f S m : R) :
    (shiftedKrylov (fastBlock β (A * χ) B (β * (1 + η))) (firstRow β (A * χ) B (β * (1 + η)) f S m) 3).det =
      -(256 * B ^ 6 * (β * (β * (1 + η)) - (A * χ) ^ 2 * B) ^ 5 *
        (β * B * f ^ 2 * S ^ 2 - β * (1 + η) * m ^ 2) ^ 2) := by
  simp [shiftedKrylov, fastBlock, firstRow, duRow, pow_succ, vecMul, dotProduct,
    Fin.sum_univ_succ, det_succ_row_zero, Fin.succAbove]
  ring
