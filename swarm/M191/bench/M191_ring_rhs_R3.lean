module

import Mathlib.Tactic.Ring

/-! M191 bench: `ring` on the R3 right-hand side alone (factors permuted, so both sides must be normalized). -/

theorem rhs_R3 {R : Type*} [CommRing R] (k η zz A χ B c S m : R) :
    -(256 * B ^ 6 * ((k - η * zz) * ((k - η * zz) * (1 + η)) - (A * χ) ^ 2 * B) ^ 5 *
        ((k - η * zz) * B * (c * (1 + η)) ^ 2 * S ^ 2 - (k - η * zz) * (1 + η) * m ^ 2) ^ 2) =
      ((k - η * zz) * B * (c * (1 + η)) ^ 2 * S ^ 2 - (k - η * zz) * (1 + η) * m ^ 2) ^ 2 *
        (-256) * ((k - η * zz) * ((k - η * zz) * (1 + η)) - (A * χ) ^ 2 * B) ^ 5 * B ^ 6 := by
  ring

/-- The same at R2 atoms (control). -/
theorem rhs_R2 {R : Type*} [CommRing R] (β a B J f S m : R) :
    -(256 * B ^ 6 * (β * J - a ^ 2 * B) ^ 5 * (β * B * f ^ 2 * S ^ 2 - J * m ^ 2) ^ 2) =
      (β * B * f ^ 2 * S ^ 2 - J * m ^ 2) ^ 2 * (-256) * (β * J - a ^ 2 * B) ^ 5 * B ^ 6 := by
  ring
