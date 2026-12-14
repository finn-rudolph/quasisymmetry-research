module

import QS.Lib.AngularDetKrylov
import Mathlib.Tactic.Ring

/-! M191 bench: shared intermediates at R3. The rows `L M^j` are produced by the two small row lemmas
(`duRow_vecMul`, `yeRow_vecMul`), so `M^j` is never expanded; one `ring` on the final `4 × 4` determinant. -/

open Matrix QS.AngularDet

theorem rows3 {R : Type*} [CommRing R] (M : Matrix (Fin 4) (Fin 4) R) (L : Fin 4 → R) :
    shiftedKrylov M L 3 = Matrix.of ![L ᵥ* M ᵥ* M ᵥ* M, L ᵥ* M ᵥ* M ᵥ* M ᵥ* M,
      L ᵥ* M ᵥ* M ᵥ* M ᵥ* M ᵥ* M, L ᵥ* M ᵥ* M ᵥ* M ᵥ* M ᵥ* M ᵥ* M] := by
  ext i j; fin_cases i <;> simp [shiftedKrylov, pow_succ]

theorem shared_R3 {R : Type*} [CommRing R] (k η zz A χ B c S m : R) :
    (shiftedKrylov (fastBlock (k - η * zz) (A * χ) B ((k - η * zz) * (1 + η)))
        (firstRow (k - η * zz) (A * χ) B ((k - η * zz) * (1 + η)) (c * (1 + η)) S m) 3).det =
      -(256 * B ^ 6 * ((k - η * zz) * ((k - η * zz) * (1 + η)) - (A * χ) ^ 2 * B) ^ 5 *
        ((k - η * zz) * B * (c * (1 + η)) ^ 2 * S ^ 2 - (k - η * zz) * (1 + η) * m ^ 2) ^ 2) := by
  rw [rows3]
  simp only [firstRow, duRow_vecMul, yeRow_vecMul]
  simp [duRow, yeRow, det_succ_row_zero, Fin.sum_univ_succ, Fin.succAbove]
  ring
