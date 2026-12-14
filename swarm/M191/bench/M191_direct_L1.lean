module

import QS.Lib.AngularDetKrylov
import Mathlib.Tactic.Ring

/-! M191 bench: monolithic route at ladder level L1 (`a = A χ`; swarm/M191/gen/ladder.py). -/

open Matrix QS.AngularDet

theorem direct_L1 {R : Type*} [CommRing R] (β A χ B J f S m : R) :
    (shiftedKrylov (fastBlock β (A * χ) B J) (firstRow β (A * χ) B J f S m) 3).det =
      -(256 * B ^ 6 * (β * J - (A * χ) ^ 2 * B) ^ 5 * (β * B * f ^ 2 * S ^ 2 - J * m ^ 2) ^ 2) := by
  simp [shiftedKrylov, fastBlock, firstRow, duRow, pow_succ, vecMul, dotProduct,
    Fin.sum_univ_succ, det_succ_row_zero, Fin.succAbove]
  ring
