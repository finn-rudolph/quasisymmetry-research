module

public import QS.Lib.CertBranchEval
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Arithmetic for substituting sparse polynomials into the two chart tables. All Laurent
denominators divide a power of the same monomial. A fraction records that power separately
from its positive integer denominator. The polynomial arithmetic and carry checks are M169's. -/

@[expose] public section

namespace QS.ChartCalc

open Cert Cert.Branch

structure Frac where
  num : CPoly
  den : ℕ
  depth : ℕ

namespace Frac

noncomputable section

def Represents {F : Type*} [Field F] [CharZero F] (x : ℕ → F) (B : ℕ) (p : Frac) (z : F) : Prop :=
  0 < p.den ∧ eval x p.num = z * (p.den : F) * mono x B ^ p.depth

def constant (n : ℤ) : Frac := ⟨[(n, 0)], 1, 0⟩

def letter (j : ℕ) : Frac := ⟨Branch.coord j, 1, 0⟩

def mul (p q : Frac) : Option Frac := do
  let f ← checkedMul p.num q.num
  return ⟨f, p.den * q.den, p.depth + q.depth⟩

/-- Raise one numerator to the common Laurent depth and integer denominator. -/
def liftNum (B scale extra : ℕ) (p : Frac) : Option CPoly := do
  let m ← timesPower [(1, B)] extra [(Int.ofNat scale, 0)]
  checkedMul m p.num

def add (B : ℕ) (p q : Frac) : Option Frac := do
  let d := p.den.lcm q.den
  let n := max p.depth q.depth
  let a ← liftNum B (d / p.den) (n - p.depth) p
  let b ← liftNum B (d / q.den) (n - q.depth) q
  return ⟨addP a b, d, n⟩

def neg (p : Frac) : Frac := ⟨negP p.num, p.den, p.depth⟩

def pow (p : Frac) : ℕ → Option Frac
  | 0 => some (constant 1)
  | n + 1 => do
    let f ← p.pow n
    p.mul f

variable {F : Type*} [Field F] [CharZero F] {x : ℕ → F} {B : ℕ} {p q r : Frac} {z w : F}

theorem represents_constant (x : ℕ → F) (B : ℕ) (n : ℤ) :
    (constant n).Represents x B n := by simp [Represents, constant, mono_zero]

theorem represents_letter (x : ℕ → F) (B j : ℕ) :
    (letter j).Represents x B (x j) := by simp [Represents, letter]

theorem Represents.mul (hp : p.Represents x B z) (hq : q.Represents x B w)
    (hr : p.mul q = some r) : r.Represents x B (z * w) := by
  obtain ⟨a, ha, hr⟩ := Option.bind_eq_some_iff.mp hr
  cases Option.some.inj hr
  exact ⟨Nat.mul_pos hp.1 hq.1, by
    dsimp
    rw [checkedMul_eval ha, hp.2, hq.2, Nat.cast_mul, pow_add]
    ring⟩

private theorem eval_liftNum {s e : ℕ} {f : CPoly} (h : liftNum B s e p = some f) :
    eval x f = (s : F) * mono x B ^ e * eval x p.num := by
  obtain ⟨m, hm, hf⟩ := Option.bind_eq_some_iff.mp h
  rw [checkedMul_eval hf, timesPower_eval hm]
  simp [mono_zero]

theorem Represents.add (hp : p.Represents x B z) (hq : q.Represents x B w)
    (hr : add B p q = some r) : r.Represents x B (z + w) := by
  unfold Frac.add at hr
  simp only [Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def, Option.some.injEq] at hr
  obtain ⟨a, ha, b, hb, rfl⟩ := hr
  let d := p.den.lcm q.den
  let n := max p.depth q.depth
  have align (l m : ℕ) (hl : l ∣ d) (hm : m ≤ n) (v : F) :
      ((d / l : ℕ) : F) * mono x B ^ (n - m) * (v * l * mono x B ^ m) =
        v * d * mono x B ^ n := by
    rw [← Nat.sub_add_cancel hm, pow_add]
    simp only [Nat.add_sub_cancel_right]
    have hcast : ((d / l : ℕ) : F) * (l : F) = d := by
      exact_mod_cast Nat.div_mul_cancel hl
    linear_combination v * mono x B ^ (n - m) * mono x B ^ m * hcast
  refine ⟨Nat.lcm_pos hp.1 hq.1, ?_⟩
  change eval x (addP a b) = (z + w) * (d : F) * mono x B ^ n
  rw [eval_addP, eval_liftNum ha, eval_liftNum hb, hp.2, hq.2,
    align _ _ (Nat.dvd_lcm_left ..) (le_max_left ..), align _ _ (Nat.dvd_lcm_right ..) (le_max_right ..)]
  ring

theorem Represents.neg (hp : p.Represents x B z) : p.neg.Represents x B (-z) := by
  exact ⟨hp.1, by simp [Frac.neg, eval_negP, hp.2]⟩

theorem Represents.pow (hp : p.Represents x B z) (n : ℕ) (h : p.pow n = some r) :
    r.Represents x B (z ^ n) := by
  induction n generalizing r with
  | zero =>
    change some (constant 1) = some r at h
    cases h
    simpa using represents_constant x B (1 : ℤ)
  | succ n ih =>
    obtain ⟨f, hf, hr⟩ := Option.bind_eq_some_iff.mp h
    rw [pow_succ']
    exact hp.mul (ih hf) hr

theorem Represents.eq_zero (hp : p.Represents x B z) (hB : mono x B ≠ 0)
    (h : p.num.isEmpty = true) : z = 0 := by
  have he := hp.2
  rw [List.isEmpty_iff.mp h, eval_nil] at he
  exact (mul_eq_zero.mp ((mul_eq_zero.mp he.symm).resolve_right (pow_ne_zero _ hB))).resolve_right
    (Nat.cast_ne_zero.mpr hp.1.ne')

end
end Frac
end QS.ChartCalc
