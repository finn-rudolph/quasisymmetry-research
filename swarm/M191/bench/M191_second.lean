module

import Mathlib.RingTheory.Derivation.Basic
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FinCases

open Matrix

example {K : Type*} [Field K] {A χ β J f c H B Cd Vu m pu Δ : K} (hJc : J * c = β * f) (hHc : H * c = χ)
    (hΔ : Δ = β * J - A ^ 2 * χ ^ 2 * B) (hΔ0 : Δ ≠ 0) (hJ : J ≠ 0) :
    (pu + Cd * (A ^ 2 * χ * H / Δ) + Vu * (-(A * β * H) / Δ)) - pu =
      -(H / J) * (A * (Vu * c * B * (A ^ 2 * χ * H / Δ) + Cd * f * (-(A * β * H) / Δ) + Vu - m) + A * m) := by
  field_simp
  subst hHc
  linear_combination (Cd * A ^ 2 * H ^ 2) * hJc + (A * H * Vu) * hΔ

def secondLeading {R : Type*} [CommRing R] (G : R) : Matrix (Fin 4) (Fin 4) R :=
  !![0, 1, G, 0; 0, 0, 0, G; 0, 0, 0, 1; 0, 0, 0, 0]

def rowStep {R : Type*} [CommRing R] (D : Derivation ℤ R R) (M : Matrix (Fin 4) (Fin 4) R)
    (C : Fin 4 → R) : Fin 4 → R :=
  fun j => D (C j) + (C ᵥ* M) j

def observability {R : Type*} [CommRing R] (D : Derivation ℤ R R) (M : Matrix (Fin 4) (Fin 4) R)
    (C : Fin 4 → R) : Matrix (Fin 4) (Fin 4) R :=
  Matrix.of fun i => (rowStep D M)^[i] C

example {R : Type*} [CommRing R] (D : Derivation ℤ R R) (G : R) :
    (observability D (secondLeading G) ![1, 0, 0, 0]).det = 3 * D G ^ 2 - 2 * G * D (D G) := by
  have h2 : D (2 : R) = 0 := by simpa using D.map_natCast 2
  have r1 : rowStep D (secondLeading G) ![1, 0, 0, 0] = ![0, 1, G, 0] := by
    ext j; fin_cases j <;> simp [rowStep, secondLeading, vecMul, dotProduct, Fin.sum_univ_succ]
  have r2 : rowStep D (secondLeading G) ![0, 1, G, 0] = ![0, 0, D G, 2 * G] := by
    ext j; fin_cases j <;> simp [rowStep, secondLeading, vecMul, dotProduct, Fin.sum_univ_succ] <;> ring
  have r3 : rowStep D (secondLeading G) ![0, 0, D G, 2 * G] = ![0, 0, D (D G), 3 * D G] := by
    ext j; fin_cases j <;> simp [rowStep, secondLeading, vecMul, dotProduct, Fin.sum_univ_succ,
      Derivation.leibniz, h2] <;> ring
  have rows : observability D (secondLeading G) ![1, 0, 0, 0] =
      Matrix.of ![![1, 0, 0, 0], ![0, 1, G, 0], ![0, 0, D G, 2 * G], ![0, 0, D (D G), 3 * D G]] := by
    ext i j; fin_cases i
    · rfl
    · simp [observability, r1]
    · simp [observability, r1, r2]
    · simp [observability, r1, r2, r3]
  rw [rows]
  simp [det_succ_row_zero, Fin.sum_univ_succ, Fin.succAbove]
  ring
