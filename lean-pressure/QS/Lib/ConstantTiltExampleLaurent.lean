module

public import QS.Lib.HalfSpeedExampleSubstitution
import Mathlib.Tactic.Ring

/-! Specialize integer rows in the Laurent ring of I₂, n, t and k.
The slots are I₂, n, t, n⁻¹, t⁻¹, k, k⁻¹, p followed by profile slots.
Reduce pairs of p's using p² = g k² - t². All substitutions are verified
at the real point, including cancellations and denominator checks. -/

@[expose] public section

namespace QS.ConstantTiltExample

open Cert QuarticExample HalfSpeedExample PressureInput

noncomputable section

def X (i : ℕ) : Scaled := ⟨1, [(1, 256^i)]⟩
def C (a : ℤ) (b : ℕ := 1) : Scaled := ⟨b, [(a, 0)]⟩
def zero : Scaled := ⟨1, []⟩
def sq (p : Scaled) := p.mul p
def neg (p : Scaled) : Scaled := ⟨p.den, negP p.num⟩

variable {x v : ℕ → ℝ} {a b : ℝ} {p q : Scaled}

theorem X_ok (x : ℕ → ℝ) (i : ℕ) : (X i).Represents x (x i) := by
  simp [Scaled.Represents, X, mono_unit]

theorem C_ok (x : ℕ → ℝ) (a : ℤ) : (C a).Represents x (a : ℝ) := by
  simp [Scaled.Represents, C, mono_zero]

theorem zero_ok (x : ℕ → ℝ) : zero.Represents x 0 := by
  simp [Scaled.Represents, zero]

theorem sq_ok (h : p.Represents x a) : (sq p).Represents x (a ^ 2) := by
  rw [sq, pow_two]; exact Scaled.mul_ok h h

theorem neg_ok (h : p.Represents x a) : (neg p).Represents x (-a) := by
  simp only [Scaled.Represents, neg, eval_negP, mul_neg] at *
  exact congrArg Neg.neg h

/-- Balanced sum with a common denominator. -/
def gather (ps : List Scaled) : Scaled :=
  let d := ps.foldl (fun r t => r.lcm t.den) 1
  if divides d ps then ⟨d, combine d ps⟩ else Scaled.bad

theorem gather_ok {f : ℤ × ℕ → Scaled} (h : ∀ t, (f t).Represents x (t.1 * mono v t.2))
    (r : CPoly) : (gather (r.map f)).Represents x (eval v r) := by
  unfold gather
  dsimp only
  generalize List.foldl _ _ _ = d
  split
  · rename_i hd
    change (d : ℝ) * eval v r = eval x (combine d (r.map f))
    rw [combine, eval_sumAll]
    induction r with
    | nil => simp
    | cons t ts ih =>
      simp only [divides, List.map_cons, List.all_cons, Bool.and_eq_true] at hd
      have ed := Nat.dvd_of_mod_eq_zero (Nat.eq_of_beq_eq_true hd.1)
      simp only [List.map_cons, sumEval_cons, eval_cons, mul_add]
      symm
      rw [scale, eval_shiftP _ _ _ _ (fun s _ i => by simpa [digit_zero_left] using digit_lt s.2 i),
        mono_zero, mul_one, ← h t, ← mul_assoc, Int.cast_natCast, ← Nat.cast_mul,
        Nat.div_mul_cancel ed, ih hd.2]
  · exact Scaled.bad_ok

def subst (cut : ℕ) (σ : ℕ → Scaled) (r : CPoly) := gather (parts cut σ r)

theorem subst_ok {cut : ℕ} {σ : ℕ → Scaled} (same : ∀ i < cut, x i = v i)
    (h : ∀ i, (σ i).Represents x (v i)) (r : CPoly) :
    (subst cut σ r).Represents x (eval v r) :=
  gather_ok (f := fun t => expand cut σ t.1 t.2 32)
    (fun t => expand_ok same h t.1 t.2 32) r

/-- Apply a linear operation on a numerator, retaining its original scale. -/
def through (q : Scaled) (p : Scaled) : Scaled := ⟨p.den * q.den, q.num⟩

theorem through_ok (h : p.Represents v a) (hq : q.Represents x (eval v p.num)) :
    (through q p).Represents x a := by
  change (↑(p.den * q.den) : ℝ) * a = eval x q.num
  rw [← hq, ← h, Nat.cast_mul]
  ring

def normalize (p : Scaled) : Scaled :=
  ⟨p.den, sumAll (p.num.map fun t =>
    [(t.1, cancelCode 1 3 (cancelCode 2 4 (cancelCode 5 6 t.2)))])⟩

structure Units (x : ℕ → ℝ) : Prop where
  n : x 1 * x 3 = 1
  t : x 2 * x 4 = 1
  k : x 5 * x 6 = 1

theorem normalize_ok (hu : Units x) (h : p.Represents x a) :
    (normalize p).Represents x a := by
  simp only [normalize, Scaled.Represents, eval_sumAll]
  rw [h]
  generalize p.num = r
  induction r with
  | nil => simp
  | cons t ts ih =>
    rw [List.map_cons, sumEval_cons, ← ih, eval_cons, eval_cons, eval_nil, add_zero,
      (mono_cancelCode x (by decide) hu.n _).1, (mono_cancelCode x (by decide) hu.t _).1,
      (mono_cancelCode x (by decide) hu.k _).1]

def power (p : Scaled) : ℕ → Scaled
  | 0 => C 1
  | i+1 => p.mul (power p i)

theorem power_ok (h : p.Represents x a) (m : ℕ) : (power p m).Represents x (a ^ m) := by
  induction m with
  | zero => simpa [power] using C_ok x 1
  | succ m ih => rw [power, pow_succ']; exact Scaled.mul_ok h ih

def pairTerm (s : Scaled) (t : ℤ × ℕ) : Scaled :=
  let j := digit t.2 7 / 2
  (power s j).mul ⟨1, [(t.1, t.2 - (j * 2) * 256^7)]⟩

def pairs (s p : Scaled) := through (gather (p.num.map (pairTerm s))) p

theorem pairs_ok (hs : q.Represents x (x 7 ^ 2)) (h : p.Represents x a) :
    (pairs q p).Represents x a := by
  apply through_ok h
  apply gather_ok
  intro t
  let j := digit t.2 7 / 2
  have he := (RowLiftAlt.mono_sub_units x (j := 7) (j * 2) t.2 (by unfold j; omega)).1
  rw [he, Nat.mul_comm j 2, pow_mul, ← mul_assoc, mul_comm _ ((x 7 ^ 2) ^ j)]
  apply Scaled.mul_ok (power_ok hs j)
  rw [Nat.mul_comm 2 j]
  simp [Scaled.Represents, j]

def small (m : ℕ) (r : CPoly) := r.all fun t => t.2 < 256^m

theorem low_eval {m : ℕ} {r : CPoly} (h : small m r = true)
    (he : ∀ i < m, x i = v i) : eval x r = eval v r := by
  induction r with
  | nil => rfl
  | cons t ts ih =>
    simp only [small, List.all_cons, Bool.and_eq_true, decide_eq_true_eq] at h
    rw [eval_cons, eval_cons, ih h.2]
    have e : mono x t.2 = mono v t.2 := by
      apply Finset.prod_congr rfl
      intro i _
      by_cases hi : i < m
      · rw [he i hi]
      have hl := h.1.trans_le (Nat.pow_le_pow_right (by decide : 0 < 256) (le_of_not_gt hi))
      simp [digit, Nat.div_eq_of_lt hl]
    rw [e]

def value (x : ℕ → ℝ) (p : Scaled) : ℝ := eval x p.num / p.den

theorem value_ok (h : p.den ≠ 0) : p.Represents x (value x p) :=
  mul_div_cancel₀ _ (by exact_mod_cast h)

def vanishes (p : Scaled) := p.den != 0 && isNil p.num

theorem vanish_ok (hv : vanishes p = true) (h : p.Represents x a) : a = 0 := by
  simp only [vanishes, Bool.and_eq_true, bne_iff_ne] at hv
  rw [Scaled.Represents, isNil_eq_true hv.2, eval_nil] at h
  exact (mul_eq_zero.mp h).resolve_left (by exact_mod_cast hv.1)

end
end QS.ConstantTiltExample
