module

import QS.Lib.AngularDetKrylov
import Mathlib.Tactic.Ring

/-!
# M191 benchmark: the first factor of `a_21` by direct expansion

The same identities as `QS.AngularDet.firstFactor_eq` and `QS.AngularDet.firstFactor_firstRow`
(`QS/Lib/AngularDetKrylov.lean`), certified without the factorization: unfold `M^3 … M^6`, the row products and
the Laplace expansion, then one `ring`. Representations (`swarm/M191/result.md`):

* R1: entries `β a B J` and row `(x, z)` as atoms; the expanded first factor has 12 terms.
* R2: atoms `β a B J f Ŝ m` and the row (18); 18 terms, degree 33.
* R3: the X155 §1 definitions inlined (`β = k - η zz`, `a = A χ`, `J = β (1 + η)`, `f = c (1 + η)`); 1041 terms.
  The direct and shared-intermediate expansions at R3 exceed a 4 GB cap (`swarm/M191/bench/`); here R3 is
  obtained from the R2 proof by instantiation, which is the cheap route.
-/

open Matrix QS.AngularDet

namespace QS.AngularDetTests

theorem direct_R1 {R : Type*} [CommRing R] (β a B J x z : R) :
    (shiftedKrylov (fastBlock β a B J) (duRow x z) 3).det =
      -(B ^ 4 * fastDelta β a B J ^ 3 * krylovQuad β B J x z ^ 2) := by
  simp [shiftedKrylov, fastBlock, duRow, fastDelta, krylovQuad, pow_succ, vecMul, dotProduct,
    Fin.sum_univ_succ, det_succ_row_zero, Fin.succAbove]
  ring

theorem direct_R2 {R : Type*} [CommRing R] (β a B J f S m : R) :
    (shiftedKrylov (fastBlock β a B J) (firstRow β a B J f S m) 3).det =
      -(256 * B ^ 6 * (β * J - a ^ 2 * B) ^ 5 * (β * B * f ^ 2 * S ^ 2 - J * m ^ 2) ^ 2) := by
  simp [shiftedKrylov, fastBlock, firstRow, duRow, pow_succ, vecMul, dotProduct,
    Fin.sum_univ_succ, det_succ_row_zero, Fin.succAbove]
  ring

/-- R3 from the R2 expansion by instantiation: the representation choice alone avoids the blow-up. -/
theorem atoms_then_R3 {R : Type*} [CommRing R] (k η zz A χ B c S m : R) :
    (shiftedKrylov (fastBlock (k - η * zz) (A * χ) B ((k - η * zz) * (1 + η)))
        (firstRow (k - η * zz) (A * χ) B ((k - η * zz) * (1 + η)) (c * (1 + η)) S m) 3).det =
      -(256 * B ^ 6 * ((k - η * zz) * ((k - η * zz) * (1 + η)) - (A * χ) ^ 2 * B) ^ 5 *
        ((k - η * zz) * B * (c * (1 + η)) ^ 2 * S ^ 2 - (k - η * zz) * (1 + η) * m ^ 2) ^ 2) :=
  direct_R2 _ _ _ _ _ _ _

end QS.AngularDetTests
