module

public import QS.Lib.QuarticExampleSubstitution
public import QS.Lib.PressureInputTable
import Mathlib.Tactic.Ring

/-! Simultaneous substitution into a row. Leave the low slots in place,
use one common denominator for the row and sum the terms with Cert.sumAll.
For the conic rows the only inverse pair used is ω and its reciprocal. -/

@[expose] public section

namespace QS.HalfSpeedExample

open Cert QuarticExample

noncomputable section

/-- Substitution in slots ≥ b. Stop once all remaining digits are below b. -/
def expand (b : ℕ) (σ : ℕ → Scaled) (c : ℤ) (m : ℕ) : ℕ → Scaled
  | 0 => Scaled.bad
  | k+1 =>
    if m < 256 ^ b then ⟨1, [(c,m)]⟩ else
    let j := m.log2 / 8
    let r := m - 256 ^ j
    if r + 256 ^ j = m ∧ digit r j < 255 then
      (σ j).mul (expand b σ c r k)
    else Scaled.bad

def parts (b : ℕ) (σ : ℕ → Scaled) (p : CPoly) : List Scaled :=
  p.map fun t => expand b σ t.1 t.2 32

def scale (D : ℕ) (p : Scaled) := shiftP (D / p.den : ℕ) 0 p.num

def divides (D : ℕ) (ps : List Scaled) := ps.all fun p => Nat.beq (D % p.den) 0

def combine (D : ℕ) (ps : List Scaled) := sumAll (ps.map (scale D))

variable {b D : ℕ} {σ : ℕ → Scaled} {x v : ℕ → ℝ}

theorem expand_ok (same : ∀ i < b, x i = v i)
    (h : ∀ i, (σ i).Represents x (v i)) (c : ℤ) (m n : ℕ) :
    (expand b σ c m n).Represents x (c * mono v m) := by
  induction n generalizing m with
  | zero => exact Scaled.bad_ok
  | succ n ih =>
    rw [expand]
    split
    · rename_i hm
      have e : mono x m = mono v m := by
        apply Finset.prod_congr rfl
        intro i _
        by_cases hi : i < b
        · rw [same i hi]
        have hl := hm.trans_le (Nat.pow_le_pow_right (by decide : 0 < 256) (le_of_not_gt hi))
        simp [digit, Nat.div_eq_of_lt hl]
      simp [Scaled.Represents, e]
    · dsimp only
      split
      · rename_i he
        have hm := mono_add_unit v _ _ he.2
        rw [he.1] at hm
        rw [hm, ← mul_assoc, mul_comm _ (v _)]
        exact Scaled.mul_ok (h _) (ih _)
      · exact Scaled.bad_ok

theorem combine_ok (same : ∀ i < b, x i = v i)
    (h : ∀ i, (σ i).Represents x (v i)) {p : CPoly}
    (hd : divides D (parts b σ p) = true) :
    eval x (combine D (parts b σ p)) = (D : ℝ) * eval v p := by
  unfold combine
  rw [eval_sumAll]
  induction p with
  | nil => simp [parts]
  | cons t p ih =>
    simp only [divides, parts, List.map_cons, List.all_cons, Bool.and_eq_true] at hd
    have ed := Nat.dvd_of_mod_eq_zero (Nat.eq_of_beq_eq_true hd.1)
    have he := expand_ok same h t.1 t.2 32
    simp only [parts, List.map_cons, sumEval_cons, eval_cons, mul_add]
    rw [scale, eval_shiftP _ _ _ _ (fun t _ i => by simpa [digit_zero_left] using digit_lt t.2 i),
      mono_zero, mul_one, ← he, ← mul_assoc, Int.cast_natCast, ← Nat.cast_mul,
      Nat.div_mul_cancel ed]
    exact congrArg (_ + ·) (ih hd.2)

def cancel (p : CPoly) :=
  sumAll (p.map fun t => [(t.1, PressureInput.cancelCode 1 4 t.2)])

theorem cancel_ok (hw : x 1 * x 4 = 1) (p : CPoly) : eval x (cancel p) = eval x p := by
  rw [cancel, eval_sumAll]
  induction p with
  | nil => simp
  | cons t p ih =>
    rw [List.map_cons, sumEval_cons, ih, eval_cons, eval_cons, eval_nil, add_zero,
      (PressureInput.mono_cancelCode x (by decide) hw _).1]

end
end QS.HalfSpeedExample
