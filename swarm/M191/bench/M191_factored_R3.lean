module

import QS.Lib.AngularDetKrylov

/-! M191 bench: the first factor identity at representation R3, factored route
(the library closed form, instantiated; no expansion). -/

open Matrix QS.AngularDet

theorem factored_R3 {R : Type*} [CommRing R] (k η zz A χ B c S m : R) :
    (shiftedKrylov (fastBlock (k - η * zz) (A * χ) B ((k - η * zz) * (1 + η)))
        (firstRow (k - η * zz) (A * χ) B ((k - η * zz) * (1 + η)) (c * (1 + η)) S m) 3).det =
      -(256 * B ^ 6 * ((k - η * zz) * ((k - η * zz) * (1 + η)) - (A * χ) ^ 2 * B) ^ 5 *
        ((k - η * zz) * B * (c * (1 + η)) ^ 2 * S ^ 2 - (k - η * zz) * (1 + η) * m ^ 2) ^ 2) :=
  firstFactor_firstRow _ _ _ _ _ _ _

theorem factored_R1 {R : Type*} [CommRing R] (β a B J x z : R) :
    (shiftedKrylov (fastBlock β a B J) (duRow x z) 3).det =
      -(B ^ 4 * fastDelta β a B J ^ 3 * krylovQuad β B J x z ^ 2) :=
  firstFactor_eq _ _ _ _ _ _
