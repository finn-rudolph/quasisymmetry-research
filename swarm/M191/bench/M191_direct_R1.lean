module

import QS.Lib.AngularDetKrylov
import Mathlib.Tactic.Ring

/-! M191 bench: the first factor identity at representation R1 (entries as atoms), monolithic route:
unfold the powers `M^3 … M^6`, the row products and the Laplace expansion, then one `ring`. -/

open Matrix QS.AngularDet

theorem direct_R1 {R : Type*} [CommRing R] (β a B J x z : R) :
    (shiftedKrylov (fastBlock β a B J) (duRow x z) 3).det =
      -(B ^ 4 * fastDelta β a B J ^ 3 * krylovQuad β B J x z ^ 2) := by
  simp [shiftedKrylov, fastBlock, duRow, fastDelta, krylovQuad, pow_succ, vecMul, dotProduct, mul_apply,
    Fin.sum_univ_succ, det_succ_row_zero, Fin.succAbove]
  ring
