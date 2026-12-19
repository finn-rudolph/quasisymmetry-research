module

public import QS.Lib.CertUnit
public import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

/-! Exact substitution for the half-speed examples. Keep one polynomial
in t⁴ per power of K, η and t modulo four. In particular the degree in t
is not limited by the byte used for a variable of the original CPoly.
A zero denominator marks a failed operation, rejected at the end. -/

@[expose] public section

namespace QS.CubicExample

open Cert

noncomputable section

/-- Integer coefficients in increasing order. -/
def horner (x : ℝ) : List ℤ → ℝ
  | [] => 0
  | a :: p => (a : ℝ) + x * horner x p

structure Profile where
  den : ℕ
  shift : ℕ
  num : List ℤ

def Profile.read (p : Profile) (t : ℝ) : ℝ := t ^ p.shift * horner (t ^ 4) p.num / p.den

namespace Arithmetic

def plus : List ℤ → List ℤ → List ℤ
  | [], q => q
  | p, [] => p
  | a :: p, b :: q => (a + b) :: plus p q

def scale (a : ℤ) (p : List ℤ) := p.map (a * ·)

def prod : List ℤ → List ℤ → List ℤ
  | [], _ => []
  | _, [] => []
  | a :: p, q => plus (scale a q) (0 :: prod p q)

def shift : ℕ → List ℤ → List ℤ
  | 0, p => p
  | i+1, p => 0 :: shift i p

/-- Cancel the lowest coefficient by an exact integer multiple of c + X H.
Incorrect division and exhausted fuel can only reject an identity. -/
def divides (c : ℤ) (H : List ℤ) : ℕ → List ℤ → Bool
  | _, [] => true
  | 0, _ :: _ => false
  | k+1, a :: p =>
    if a = 0 then divides c H k p
    else
      let q := a / c
      decide (q * c = a) && divides c H k (plus p (scale (-q) H))

variable {x : ℝ}

theorem plus_ok (p q : List ℤ) : horner x (plus p q) = horner x p + horner x q := by
  induction p generalizing q with
  | nil => simp [plus, horner]
  | cons a p ih =>
    cases q with
    | nil => simp [plus, horner]
    | cons b q =>
      rw [plus, horner, horner, horner, ih, Int.cast_add]
      ring

theorem scale_ok (c : ℤ) (p : List ℤ) : horner x (scale c p) = (c : ℝ) * horner x p := by
  induction p with
  | nil => simp [scale, horner]
  | cons a p ih =>
    rw [show scale c (a :: p) = c*a :: scale c p from rfl, horner, ih, horner, Int.cast_mul]
    ring

theorem prod_ok (p q : List ℤ) : horner x (prod p q) = horner x p * horner x q := by
  induction p with
  | nil => simp [prod, horner]
  | cons a p ih =>
    cases q with
    | nil => simp [prod, horner]
    | cons b q =>
      simp only [prod, plus_ok, scale_ok, ih, horner, Int.cast_zero]
      ring

theorem shift_ok (i : ℕ) (p : List ℤ) : horner x (shift i p) = x ^ i * horner x p := by
  induction i with
  | zero => simp [shift]
  | succ i ih => rw [shift, horner, ih, Int.cast_zero, zero_add, pow_succ']; ring

theorem divides_ok {c : ℤ} {H p : List ℤ} {k : ℕ}
    (h : horner x (c :: H) = 0) (hp : divides c H k p = true) : horner x p = 0 := by
  induction k generalizing p with
  | zero => cases p <;> simp_all [divides, horner]
  | succ k ih =>
    cases p with
    | nil => rfl
    | cons a p =>
      rw [divides] at hp
      split at hp
      · subst a; simp [horner, ih hp]
      · simp only [Bool.and_eq_true, decide_eq_true_eq] at hp
        have hd := ih hp.2
        rw [plus_ok, scale_ok, Int.cast_neg] at hd
        rw [horner, ← hp.1, Int.cast_mul, show horner x p = (↑(a / c) : ℝ) * horner x H by
          rw [neg_mul, ← sub_eq_add_neg, sub_eq_zero] at hd; exact hd]
        rw [horner] at h
        rw [show (c : ℝ) = -(x * horner x H) from eq_neg_of_add_eq_zero_left h]
        ring

/-- A single monomial in K and η, times a profile. -/
structure Term where
  k : ℕ
  e : ℕ
  p : Profile

def fixed (p : Profile) : Term := ⟨0, 0, p⟩
def scalar (a : ℤ) : Term := fixed ⟨1, 0, [a]⟩
def bad : Term := fixed ⟨0, 0, []⟩
def axis (k e : ℕ) : Term := ⟨k, e, ⟨1, 0, [1]⟩⟩

def times (a b : Term) : Term :=
  ⟨a.k+b.k, a.e+b.e, ⟨a.p.den*b.p.den, a.p.shift+b.p.shift, prod a.p.num b.p.num⟩⟩

def normalize (a : Term) : Term :=
  ⟨a.k, a.e, ⟨a.p.den, a.p.shift % 4, shift (a.p.shift / 4) a.p.num⟩⟩

def same (a b : Term) : Prop := a.k = b.k ∧ a.e = b.e ∧ a.p.shift = b.p.shift

def combine (a b : Term) : Term :=
  let d := a.p.den.lcm b.p.den
  ⟨a.k, a.e, ⟨d, a.p.shift, plus (scale (d / a.p.den : ℕ) a.p.num)
    (scale (d / b.p.den : ℕ) b.p.num)⟩⟩

def collect (a : Term) : List Term → List Term
  | [] => [a]
  | b :: bs =>
    if a.k = b.k ∧ a.e = b.e ∧ a.p.shift = b.p.shift then combine a b :: bs
    else b :: collect a bs

/-- As in QuarticExample.Scaled.term, strip one factor at the top occupied byte. -/
def term (σ : ℕ → Term) (c : ℤ) (m : ℕ) : ℕ → Term
  | 0 => bad
  | n+1 =>
    if m = 0 then scalar c else
    let j := m.log2 / 8
    let r := m - 256 ^ j
    if r + 256 ^ j = m ∧ digit r j < 255 then
      times (σ j) (term σ c r n)
    else bad

def subst (σ : ℕ → Term) (extra : List Term) : CPoly → List Term
  | [] => extra
  | (c,m) :: ts => collect (normalize (term σ c m 32)) (subst σ extra ts)

def check (P : List ℤ) (ts : List Term) : Bool :=
  match P with
  | [] => false
  | c :: H => ts.all fun a => !(Nat.beq a.p.den 0) && divides c H 256 a.p.num

def Rep (t K E : ℝ) (a : Term) (y : ℝ) : Prop :=
  (a.p.den : ℝ) * y = K ^ a.k * E ^ a.e * (t ^ a.p.shift * horner (t ^ 4) a.p.num)

inductive Sum (t K E : ℝ) : List Term → ℝ → Prop where
  | nil : Sum t K E [] 0
  | cons {a as u v} : Rep t K E a u → Sum t K E as v → Sum t K E (a :: as) (u + v)

variable {t K E u v : ℝ} {a b : Term} {bs : List Term} {σ : ℕ → Term} {y : ℕ → ℝ}

theorem fixed_ok {p : Profile} (hd : p.den ≠ 0) : Rep t K E (fixed p) (p.read t) := by
  simp [Rep, fixed, Profile.read, mul_div_cancel₀ _ (show (p.den : ℝ) ≠ 0 by exact_mod_cast hd)]

theorem scalar_ok (c : ℤ) : Rep t K E (scalar c) c := by simp [Rep, scalar, fixed, horner]

theorem bad_ok : Rep t K E bad u := by simp [Rep, bad, fixed, horner]

theorem axis_ok (k e : ℕ) : Rep t K E (axis k e) (K ^ k * E ^ e) := by simp [Rep, axis, horner]

theorem times_ok (ha : Rep t K E a u) (hb : Rep t K E b v) : Rep t K E (times a b) (u*v) := by
  simp only [Rep, times, Nat.cast_mul, prod_ok, pow_add] at *
  rw [mul_mul_mul_comm (a.p.den : ℝ) _ u v, ha, hb]
  ring

theorem normalize_ok (ha : Rep t K E a u) : Rep t K E (normalize a) u := by
  simp only [Rep, normalize, shift_ok, ← pow_mul, ← mul_assoc, ← pow_add, Nat.mod_add_div] at *
  rw [ha]

private theorem scaled (ha : Rep t K E a u) {d : ℕ} (h : a.p.den ∣ d) :
    K ^ a.k * E ^ a.e * (t ^ a.p.shift * horner (t ^ 4) (scale (d/a.p.den : ℕ) a.p.num)) =
      (d : ℝ) * u := by
  rw [scale_ok, Int.cast_natCast, mul_left_comm (t ^ a.p.shift),
    mul_left_comm (K ^ a.k * E ^ a.e), ← ha, ← mul_assoc, ← Nat.cast_mul, Nat.div_mul_cancel h]

theorem combine_ok (ha : Rep t K E a u) (hb : Rep t K E b v) (he : same a b) :
    Rep t K E (combine a b) (u+v) := by
  simp only [Rep, combine, plus_ok, mul_add]
  rw [scaled ha (Nat.dvd_lcm_left _ _), he.1, he.2.1, he.2.2, scaled hb (Nat.dvd_lcm_right _ _)]

theorem collect_ok (ha : Rep t K E a u) (hb : Sum t K E bs v) :
    Sum t K E (collect a bs) (u+v) := by
  induction hb with
  | nil => rw [collect]; exact .cons ha .nil
  | @cons b bs r s h h' ih =>
    rw [collect]
    split
    · rename_i he
      rw [← add_assoc]
      exact .cons (combine_ok ha h he) h'
    · rw [add_left_comm]
      exact .cons h ih

theorem term_ok (h : ∀ i, Rep t K E (σ i) (y i)) (c : ℤ) (m n : ℕ) :
    Rep t K E (term σ c m n) (c * mono y m) := by
  induction n generalizing m with
  | zero => exact bad_ok
  | succ n ih =>
    rw [term]
    split
    · subst m; rw [mono_zero, mul_one]; exact scalar_ok _
    · dsimp only
      split
      · rename_i he
        have hm := mono_add_unit y _ _ he.2
        rw [he.1] at hm
        rw [hm, ← mul_assoc, mul_comm _ (y _)]
        exact times_ok (h _) (ih _)
      · exact bad_ok

theorem subst_ok (h : ∀ i, Rep t K E (σ i) (y i)) (hs : Sum t K E bs v) (p : CPoly) :
    Sum t K E (subst σ bs p) (eval y p + v) := by
  induction p with
  | nil => rw [eval_nil, zero_add]; exact hs
  | cons w p ih =>
    obtain ⟨c,m⟩ := w
    rw [eval_cons, add_assoc]
    exact collect_ok (normalize_ok (term_ok h c m 32)) ih

theorem check_ok {P : List ℤ} (he : horner (t ^ 4) P = 0) (hs : Sum t K E bs v)
    (hc : check P bs = true) : v = 0 := by
  cases P with
  | nil => simp [check] at hc
  | cons c H =>
    unfold check at hc
    induction hs with
    | nil => rfl
    | @cons a as u v ha hv ih =>
      simp only [List.all_cons, Bool.and_eq_true, Bool.not_eq_true'] at hc
      have hd : a.p.den ≠ 0 := fun h => by simp [h] at hc
      rw [ih hc.2, add_zero]
      rw [Rep, divides_ok he hc.1.2, mul_zero, mul_zero] at ha
      exact (mul_eq_zero.mp ha).resolve_left (by exact_mod_cast hd)

end Arithmetic
end
end QS.CubicExample
