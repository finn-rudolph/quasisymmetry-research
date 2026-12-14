module

public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
public import Mathlib.LinearAlgebra.Matrix.Notation
public import Mathlib.RingTheory.Derivation.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FinCases

/-!
# The second factor of the angular determinant (X155): the cancellation (19) and the leading term (21)

Source: `swarm/X155/determinant.md` §4 and `swarm/X155/REVIEW.md` §3, graph `776ed0e6`, companion 34.

* `secondFactor_cancel` is (19): `a_s - p_u = -F_* (b_s + A m)`, with `d_* = A^2 χ H / Δ`, `u_* = -A β H / Δ`,
  `F_* = H / J`. It holds for **arbitrary** coefficients `C_d`, `V_u`, `m`, `p_u`: only `J c = β f`
  (`J = β f / c`) and `H c = χ` (`H = χ / c`) enter, besides `Δ ≠ 0`, `J ≠ 0`.
* `det_observability_secondLeading` is the algebra behind (21): for the leading system
  `Ż_0 = Z_1 + G w`, `Ż_1 = G r`, `ẇ = r`, `ṙ = 0` the rows of the output `Z_0` and its first three
  derivatives have determinant `3 Ġ^2 - 2 G G̈`, for any derivation (the dot). The perturbation argument of §4
  (the `O(ξ)` fractions of (20) do not enter at order `2j`) is not formalized here.
-/

@[expose] public section

namespace QS.AngularDet

open Matrix

section Defs

variable {R : Type*} [CommRing R]

/-- The leading part of the system (20) for the second factor, in the columns `(Z_0, Z_1, w, r)`:
`Ż_0 = Z_1 + G w`, `Ż_1 = G r`, `ẇ = r`, `ṙ = 0` (the fractions of (20) are `O(ξ)` and dropped). -/
def secondLeading (G : R) : Matrix (Fin 4) (Fin 4) R :=
  !![0, 1, G, 0;
     0, 0, 0, G;
     0, 0, 0, 1;
     0, 0, 0, 0]

/-- One step `C ↦ T C + C M` of the row recursion (16), the derivation `T` acting entrywise. -/
def rowStep (D : Derivation ℤ R R) (M : Matrix (Fin 4) (Fin 4) R) (C : Fin 4 → R) : Fin 4 → R :=
  fun j => D (C j) + (C ᵥ* M) j

/-- The matrix of the rows `C, T C + C M, …` (three steps): the successive derivatives of an output. -/
def observability (D : Derivation ℤ R R) (M : Matrix (Fin 4) (Fin 4) R) (C : Fin 4 → R) :
    Matrix (Fin 4) (Fin 4) R :=
  Matrix.of fun i => (rowStep D M)^[i] C

end Defs

/-- **(19):** `a_s - p_u = -F_* (b_s + A m)`. -/
theorem secondFactor_cancel {K : Type*} [Field K] {A χ β J f c H B Cd Vu m pu Δ : K}
    (hJc : J * c = β * f) (hHc : H * c = χ) (hΔ : Δ = β * J - A ^ 2 * χ ^ 2 * B) (hΔ0 : Δ ≠ 0)
    (hJ : J ≠ 0) :
    (pu + Cd * (A ^ 2 * χ * H / Δ) + Vu * (-(A * β * H) / Δ)) - pu =
      -(H / J) * (A * (Vu * c * B * (A ^ 2 * χ * H / Δ) + Cd * f * (-(A * β * H) / Δ) + Vu - m) + A * m) := by
  field_simp
  subst hHc
  linear_combination (Cd * A ^ 2 * H ^ 2) * hJc + (A * H * Vu) * hΔ

variable {R : Type*} [CommRing R]

theorem rowStep_secondLeading_one (D : Derivation ℤ R R) (G : R) :
    rowStep D (secondLeading G) ![1, 0, 0, 0] = ![0, 1, G, 0] := by
  ext j; fin_cases j <;> simp [rowStep, secondLeading, vecMul, dotProduct, Fin.sum_univ_succ]

theorem rowStep_secondLeading_two (D : Derivation ℤ R R) (G : R) :
    rowStep D (secondLeading G) ![0, 1, G, 0] = ![0, 0, D G, 2 * G] := by
  ext j; fin_cases j <;> simp [rowStep, secondLeading, vecMul, dotProduct, Fin.sum_univ_succ]
  ring

theorem rowStep_secondLeading_three (D : Derivation ℤ R R) (G : R) :
    rowStep D (secondLeading G) ![0, 0, D G, 2 * G] = ![0, 0, D (D G), 3 * D G] := by
  have h2 : D (2 : R) = 0 := by simpa using D.map_natCast 2
  ext j; fin_cases j <;> simp [rowStep, secondLeading, vecMul, dotProduct, Fin.sum_univ_succ,
    Derivation.leibniz, h2]
  ring

/-- **(21), leading term:** the output `Z_0` of the leading system has observability determinant
`3 Ġ^2 - 2 G G̈`. -/
theorem det_observability_secondLeading (D : Derivation ℤ R R) (G : R) :
    (observability D (secondLeading G) ![1, 0, 0, 0]).det = 3 * D G ^ 2 - 2 * G * D (D G) := by
  have rows : observability D (secondLeading G) ![1, 0, 0, 0] =
      Matrix.of ![![1, 0, 0, 0], ![0, 1, G, 0], ![0, 0, D G, 2 * G], ![0, 0, D (D G), 3 * D G]] := by
    ext i j; fin_cases i
    · rfl
    · simp [observability, rowStep_secondLeading_one]
    · simp [observability, rowStep_secondLeading_one, rowStep_secondLeading_two]
    · simp [observability, rowStep_secondLeading_one, rowStep_secondLeading_two, rowStep_secondLeading_three]
  rw [rows]
  simp [det_succ_row_zero, Fin.sum_univ_succ, Fin.succAbove]
  ring

end QS.AngularDet
