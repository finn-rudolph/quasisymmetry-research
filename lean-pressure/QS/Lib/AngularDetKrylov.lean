module

public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
public import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FinCases

/-!
# The first factor of the angular determinant (X155)

Source: `swarm/X155/determinant.md` §§2–3 and `swarm/X155/REVIEW.md` §3, graph `776ed0e6`, companion 34
`ZeroPairingJoin`. In the scaled degree count the top coefficient `a_21` of the angular polynomial is, up to sign,
the product of two determinants. The first is `det [L_f M_f^3; L_f M_f^4; L_f M_f^5; L_f M_f^6]`, where `M_f` is
the invertible fast block of the leading matrix in the columns `(y, d, u, e)` and `L_f` is the first fast row (18).

Rows act on the right (`C ↦ C M`, the row recursion of (16)). In the columns `(y, d, u, e)`
`M_f` sends `y' = β d + a u`, `d' = e`, `u' = B y`, `e' = a B d + J u` with `a = A χ`, `B = B_0`.

This file proves, over any commutative ring, the closed form
`det [L M^(s+i)]_{i<4} = B Q(x,z)^2 (det M)^s`, `det M = -B Δ`, `Δ = β J - a^2 B`, `Q = J x^2 - β B z^2`,
for every row `L = (0, x, z, 0)`, and with (18) `Q(L_f) = 16 Δ B (β B f^2 Ŝ^2 - J m^2)`.
Over an ordered field with `B < 0 < β J` the row determinant (`s = 0`) vanishes only at `x = z = 0`: this is the
cyclicity claim of §3, with an explicit value. The proof factors through `det_mul` (the shift by `M^s`) and the
block structure of the Krylov rows (`(d,u)` rows and `(y,e)` rows alternate), so its cost does not depend on how
the entries are represented.
-/

@[expose] public section

namespace QS.AngularDet

open Matrix

variable {R : Type*} [CommRing R]

/-- The fast block `M_f` of X155 (17) in the columns `(y, d, u, e)`, acting on rows on the right. -/
def fastBlock (β a B J : R) : Matrix (Fin 4) (Fin 4) R :=
  !![0, β, a, 0;
     0, 0, 0, 1;
     B, 0, 0, 0;
     0, a * B, J, 0]

/-- A row supported on the `(d, u)` columns. -/
def duRow (x z : R) : Fin 4 → R := ![0, x, z, 0]

/-- A row supported on the `(y, e)` columns. -/
def yeRow (p q : R) : Fin 4 → R := ![p, 0, 0, q]

/-- The quadratic form `Q(x, z) = J x^2 - β B z^2`: the `2 × 2` Krylov determinant of `M_f^2` on `(d, u)`. -/
def krylovQuad (β B J x z : R) : R := J * x ^ 2 - β * B * z ^ 2

/-- `Δ = β J - a^2 B` of X155 §2. -/
def fastDelta (β a B J : R) : R := β * J - a ^ 2 * B

/-- The matrix with rows `L M^(s+i)`, `i = 0, 1, 2, 3`. -/
def shiftedKrylov (M : Matrix (Fin 4) (Fin 4) R) (L : Fin 4 → R) (s : ℕ) : Matrix (Fin 4) (Fin 4) R :=
  Matrix.of fun i => L ᵥ* M ^ (s + (i : ℕ))

/-- Shifting the rows by `s` powers is right multiplication by `M^s`. -/
theorem shiftedKrylov_eq_mul (M : Matrix (Fin 4) (Fin 4) R) (L : Fin 4 → R) (s : ℕ) :
    shiftedKrylov M L s = shiftedKrylov M L 0 * M ^ s := by
  ext i j
  rw [mul_apply_eq_vecMul]
  show (L ᵥ* M ^ (s + (i : ℕ))) j = ((L ᵥ* M ^ (0 + (i : ℕ))) ᵥ* M ^ s) j
  rw [vecMul_vecMul, ← pow_add, zero_add, add_comm]

theorem det_shiftedKrylov (M : Matrix (Fin 4) (Fin 4) R) (L : Fin 4 → R) (s : ℕ) :
    (shiftedKrylov M L s).det = (shiftedKrylov M L 0).det * M.det ^ s := by
  rw [shiftedKrylov_eq_mul, det_mul, det_pow]

theorem det_fastBlock (β a B J : R) : (fastBlock β a B J).det = -B * fastDelta β a B J := by
  simp [fastBlock, fastDelta, det_succ_row_zero, Fin.sum_univ_succ, Fin.succAbove]
  ring

theorem duRow_vecMul (β a B J x z : R) : duRow x z ᵥ* fastBlock β a B J = yeRow (z * B) x := by
  ext j
  fin_cases j <;> simp [duRow, yeRow, fastBlock, vecMul, dotProduct, Fin.sum_univ_succ]

theorem yeRow_vecMul (β a B J p q : R) :
    yeRow p q ᵥ* fastBlock β a B J = duRow (p * β + q * (a * B)) (p * a + q * J) := by
  ext j
  fin_cases j <;> simp [duRow, yeRow, fastBlock, vecMul, dotProduct, Fin.sum_univ_succ]

/-- The Krylov matrix `[L; L M; L M^2; L M^3]` for `L = (0, x, z, 0)`, written out. -/
theorem shiftedKrylov_zero (β a B J x z : R) :
    shiftedKrylov (fastBlock β a B J) (duRow x z) 0 =
      let x' := z * B * β + x * (a * B)
      let z' := z * B * a + x * J
      Matrix.of ![duRow x z, yeRow (z * B) x, duRow x' z', yeRow (z' * B) x'] := by
  ext i j
  fin_cases i
  · simp [shiftedKrylov]
  · simp [shiftedKrylov, duRow_vecMul]
  · simp [shiftedKrylov, pow_succ, ← vecMul_vecMul, duRow_vecMul, yeRow_vecMul]
  · simp [shiftedKrylov, pow_succ, ← vecMul_vecMul, duRow_vecMul, yeRow_vecMul]

/-- The Krylov determinant of a `(d, u)` row: `det [L; L M; L M^2; L M^3] = B Q^2`. -/
theorem det_krylov (β a B J x z : R) :
    (shiftedKrylov (fastBlock β a B J) (duRow x z) 0).det = B * krylovQuad β B J x z ^ 2 := by
  rw [shiftedKrylov_zero]
  simp [duRow, yeRow, krylovQuad, det_succ_row_zero, Fin.sum_univ_succ, Fin.succAbove]
  ring

/-- The general shifted closed form: `det [L M^(s+i)]_{i<4} = B Q^2 (-B Δ)^s`. -/
theorem det_shiftedKrylov_fastBlock (β a B J x z : R) (s : ℕ) :
    (shiftedKrylov (fastBlock β a B J) (duRow x z) s).det =
      B * krylovQuad β B J x z ^ 2 * (-B * fastDelta β a B J) ^ s := by
  rw [det_shiftedKrylov, det_krylov, det_fastBlock]

/-- **The first factor of `a_21`** (X155 §2, rows `j = 3, …, 6`): `-B^4 Δ^3 Q^2`. -/
theorem firstFactor_eq (β a B J x z : R) :
    (shiftedKrylov (fastBlock β a B J) (duRow x z) 3).det =
      -(B ^ 4 * fastDelta β a B J ^ 3 * krylovQuad β B J x z ^ 2) := by
  rw [det_shiftedKrylov_fastBlock]
  ring

/-- The first fast row (18): `L_f = -4 (f B Ŝ (β, a) + m (a B, J))` on `(d, u)`. -/
def firstRow (β a B J f S m : R) : Fin 4 → R :=
  duRow (-4 * (f * B * S * β + m * (a * B))) (-4 * (f * B * S * a + m * J))

/-- `Q(L_f) = 16 Δ B (β B f^2 Ŝ^2 - J m^2)`: the cross terms cancel. -/
theorem krylovQuad_firstRow (β a B J f S m : R) :
    krylovQuad β B J (-4 * (f * B * S * β + m * (a * B))) (-4 * (f * B * S * a + m * J)) =
      16 * fastDelta β a B J * B * (β * B * f ^ 2 * S ^ 2 - J * m ^ 2) := by
  simp only [krylovQuad, fastDelta]
  ring

/-- **Closed form of the first factor at the row (18):** `-256 B^6 Δ^5 (β B f^2 Ŝ^2 - J m^2)^2`. -/
theorem firstFactor_firstRow (β a B J f S m : R) :
    (shiftedKrylov (fastBlock β a B J) (firstRow β a B J f S m) 3).det =
      -(256 * B ^ 6 * fastDelta β a B J ^ 5 * (β * B * f ^ 2 * S ^ 2 - J * m ^ 2) ^ 2) := by
  rw [firstRow, firstFactor_eq, krylovQuad_firstRow]
  ring

end QS.AngularDet

namespace QS.AngularDet

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- With `B < 0 < β J` the form `Q` is definite: `β Q = (β J) x^2 + β^2 (-B) z^2`. -/
theorem krylovQuad_ne_zero {β B J x z : K} (hB : B < 0) (hβJ : 0 < β * J) (hxz : x ≠ 0 ∨ z ≠ 0) :
    krylovQuad β B J x z ≠ 0 := by
  intro hQ
  have hβ : β ≠ 0 := by rintro rfl; simp at hβJ
  have key : β * krylovQuad β B J x z = (β * J) * x ^ 2 + β ^ 2 * (-B) * z ^ 2 := by
    simp only [krylovQuad]; ring
  rw [hQ, mul_zero] at key
  have h1 : 0 ≤ (β * J) * x ^ 2 := by positivity
  have h2 : 0 ≤ β ^ 2 * (-B) * z ^ 2 := mul_nonneg (mul_nonneg (sq_nonneg β) (by linarith)) (sq_nonneg z)
  have hx : (β * J) * x ^ 2 = 0 := by linarith
  have hz : β ^ 2 * (-B) * z ^ 2 = 0 := by linarith
  rcases hxz with hx0 | hz0
  · exact hx0 (pow_eq_zero_iff (n := 2) (by norm_num) |>.mp
      ((mul_eq_zero.mp hx).resolve_left hβJ.ne'))
  · have hb : β ^ 2 * (-B) ≠ 0 := mul_ne_zero (pow_ne_zero 2 hβ) (by linarith)
    exact hz0 (pow_eq_zero_iff (n := 2) (by norm_num) |>.mp ((mul_eq_zero.mp hz).resolve_left hb))

theorem fastDelta_pos {β a B J : K} (hB : B < 0) (hβJ : 0 < β * J) : 0 < fastDelta β a B J := by
  have : 0 ≤ a ^ 2 * (-B) := mul_nonneg (sq_nonneg a) (by linarith)
  simp only [fastDelta]; linarith

/-- **Cyclicity (X155 §3):** every nonzero real `(d, u)` row is cyclic for `M_f`, all shifts included. -/
theorem det_shiftedKrylov_ne_zero {β a B J x z : K} (hB : B < 0) (hβJ : 0 < β * J)
    (hxz : x ≠ 0 ∨ z ≠ 0) (s : ℕ) :
    (shiftedKrylov (fastBlock β a B J) (duRow x z) s).det ≠ 0 := by
  rw [det_shiftedKrylov_fastBlock]
  have hΔ := fastDelta_pos (a := a) hB hβJ
  exact mul_ne_zero (mul_ne_zero hB.ne (pow_ne_zero 2 (krylovQuad_ne_zero hB hβJ hxz)))
    (pow_ne_zero s (mul_ne_zero (by linarith) hΔ.ne'))

/-- **The first factor vanishes exactly when `m = Ŝ = 0`** (for `f ≠ 0`, `B < 0 < β J`). -/
theorem firstFactor_firstRow_eq_zero_iff {β a B J f S m : K} (hB : B < 0) (hβJ : 0 < β * J)
    (hf : f ≠ 0) :
    (shiftedKrylov (fastBlock β a B J) (firstRow β a B J f S m) 3).det = 0 ↔ S = 0 ∧ m = 0 := by
  have hΔ := fastDelta_pos (a := a) hB hβJ
  have hβ : β ≠ 0 := by rintro rfl; simp at hβJ
  constructor
  · intro h
    rw [firstFactor_firstRow, neg_eq_zero] at h
    have hW : β * B * f ^ 2 * S ^ 2 - J * m ^ 2 = 0 := by
      have h6 : (256 : K) * B ^ 6 * fastDelta β a B J ^ 5 ≠ 0 :=
        mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 6 hB.ne)) (pow_ne_zero 5 hΔ.ne')
      exact pow_eq_zero_iff (n := 2) (by norm_num) |>.mp ((mul_eq_zero.mp h).resolve_left h6)
    -- multiply by `-β`: `β^2 (-B) f^2 S^2 + (β J) m^2 = 0`, a sum of two nonnegative terms
    have key : β ^ 2 * (-B) * f ^ 2 * S ^ 2 + (β * J) * m ^ 2 = 0 := by
      linear_combination (-β) * hW
    have h1 : 0 ≤ β ^ 2 * (-B) * f ^ 2 * S ^ 2 :=
      mul_nonneg (mul_nonneg (mul_nonneg (sq_nonneg β) (by linarith)) (sq_nonneg f)) (sq_nonneg S)
    have h2 : 0 ≤ (β * J) * m ^ 2 := by positivity
    have hS : β ^ 2 * (-B) * f ^ 2 * S ^ 2 = 0 := by linarith
    have hm : (β * J) * m ^ 2 = 0 := by linarith
    have hc : β ^ 2 * (-B) * f ^ 2 ≠ 0 :=
      mul_ne_zero (mul_ne_zero (pow_ne_zero 2 hβ) (by linarith)) (pow_ne_zero 2 hf)
    exact ⟨pow_eq_zero_iff (n := 2) (by norm_num) |>.mp ((mul_eq_zero.mp hS).resolve_left hc),
      pow_eq_zero_iff (n := 2) (by norm_num) |>.mp ((mul_eq_zero.mp hm).resolve_left hβJ.ne')⟩
  · rintro ⟨rfl, rfl⟩
    rw [firstFactor_firstRow]
    ring

end QS.AngularDet
