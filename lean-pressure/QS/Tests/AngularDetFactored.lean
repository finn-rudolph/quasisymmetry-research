module

import QS.Lib.AngularDetKrylov

/-!
# M191 benchmark: the first factor of `a_21` by the factored route

The same three statements as `QS/Tests/AngularDetDirect.lean`, now from the library closed form
(`det_mul` shift, `2 × 2` blocks of the Krylov rows). Negative tests: `QS/Tests/AngularDetNegative.lean`.
-/

open Matrix QS.AngularDet

namespace QS.AngularDetTests

theorem factored_R1 {R : Type*} [CommRing R] (β a B J x z : R) :
    (shiftedKrylov (fastBlock β a B J) (duRow x z) 3).det =
      -(B ^ 4 * fastDelta β a B J ^ 3 * krylovQuad β B J x z ^ 2) :=
  firstFactor_eq _ _ _ _ _ _

theorem factored_R2 {R : Type*} [CommRing R] (β a B J f S m : R) :
    (shiftedKrylov (fastBlock β a B J) (firstRow β a B J f S m) 3).det =
      -(256 * B ^ 6 * (β * J - a ^ 2 * B) ^ 5 * (β * B * f ^ 2 * S ^ 2 - J * m ^ 2) ^ 2) :=
  firstFactor_firstRow _ _ _ _ _ _ _

theorem factored_R3 {R : Type*} [CommRing R] (k η zz A χ B c S m : R) :
    (shiftedKrylov (fastBlock (k - η * zz) (A * χ) B ((k - η * zz) * (1 + η)))
        (firstRow (k - η * zz) (A * χ) B ((k - η * zz) * (1 + η)) (c * (1 + η)) S m) 3).det =
      -(256 * B ^ 6 * ((k - η * zz) * ((k - η * zz) * (1 + η)) - (A * χ) ^ 2 * B) ^ 5 *
        ((k - η * zz) * B * (c * (1 + η)) ^ 2 * S ^ 2 - (k - η * zz) * (1 + η) * m ^ 2) ^ 2) :=
  firstFactor_firstRow _ _ _ _ _ _ _

end QS.AngularDetTests
