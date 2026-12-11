module

public import QS.Lib.CertBranchSubstitution
public import QS.Lib.ChartExpressions
import Mathlib.Tactic.Ring

/-! Normalization and specialization of integer polynomials modulo a power of the
first coordinate. All operations use the ordinary ring quotient, so the
parameter need not generate the maximal ideal. -/

@[expose] public section
namespace QS.Cert.Cutoff
open Branch

noncomputable section

/-- Remove a common power of the first coordinate. The caller checks every exponent. -/
def remove (s : ℕ) (p : CPoly) : CPoly := p.map fun (a,m) => (a,m-s)

theorem remove_spec {R : Type*} [CommRing R] (x : ℕ → R) (s : ℕ) (p : CPoly)
    (h : p.all (fun u => s ≤ u.2 % 256) = true) :
    eval x p = x 0^s * eval x (remove s p) := by
  induction p with
  | nil => simp [remove]
  | cons u p ih =>
    obtain ⟨a,m⟩ := u
    obtain ⟨hm,hp⟩ := Bool.and_eq_true_iff.mp h
    have hs : s ≤ digit m 0 := by simpa [digit] using of_decide_eq_true hm
    have he := mono_remove x hs
    simp only [Nat.pow_zero,Nat.mul_one] at he
    rw [eval_cons,ih hp]
    change _ = x 0 ^ s * ((a : R) * mono x (m-s) + eval x (remove s p))
    rw [he]; ring

def low (n : ℕ) (p : CPoly) : CPoly := p.filter fun u => u.2 % 256 < n

theorem low_spec {R : Type*} [CommRing R] (x : ℕ → R) {n : ℕ} (hn : x 0^n = 0)
    (p : CPoly) : eval x (low n p) = eval x p := by
  induction p with
  | nil => rfl
  | cons u p ih =>
    obtain ⟨c,m⟩ := u
    by_cases h : m % 256 < n
    · simpa [low,h,eval_cons] using congrArg (fun b => (c : R)*mono x m + b) ih
    · have hs : n ≤ digit m 0 := by simpa [digit] using Nat.le_of_not_gt h
      have he := mono_remove x hs
      rw [hn,mul_zero] at he
      simpa [low,h,eval_cons,he] using ih

def times (n : ℕ) (p q : CPoly) : Option CPoly := do
  let r ← checkedMul p q
  return low n r

private theorem times_spec {R : Type*} [CommRing R] (x : ℕ → R) {n : ℕ} (hn : x 0^n = 0)
    {p q r : CPoly} (hr : times n p q = some r) :
    eval x r = eval x p * eval x q := by
  obtain ⟨s,hs,he⟩ := Option.bind_eq_some_iff.mp hr
  cases Option.some.inj he
  rw [low_spec x hn]
  unfold checkedMul at hs
  cases hc : noCarry (orAll p) (orAll q) <;> simp [hc] at hs
  subst s
  exact eval_mulP x p q hc

def power (n : ℕ) (p : CPoly) : ℕ → CPoly → Option CPoly
  | 0, acc => some acc
  | e+1, acc => do power n p e (← times n acc p)

private theorem power_spec {R : Type*} [CommRing R] (x : ℕ → R) {n : ℕ} (hn : x 0^n = 0)
    (p : CPoly) {e : ℕ} {a r : CPoly} (hr : power n p e a = some r) :
    eval x r = eval x a * eval x p ^ e := by
  induction e generalizing a with
  | zero => cases hr; simp
  | succ e ih =>
    obtain ⟨s,hs,he⟩ := Option.bind_eq_some_iff.mp hr
    rw [ih he,times_spec x hn hs,pow_succ]; ring

/-- Decode a monomial, with an explicit bound on the number of digits. -/
def term (n : ℕ) : ℕ → (ℕ → CPoly) → ℕ → CPoly → Option CPoly
  | 0, _, m, acc => if m = 0 then some acc else none
  | k+1, v, m, acc =>
    if m = 0 then some acc else do
      let a ← power n (v 0) (m%256) acc
      term n k (fun j => v (j+1)) (m/256) a

private theorem term_spec {R : Type*} [CommRing R] (x : ℕ → R) {n : ℕ} (hn : x 0^n = 0)
    (k : ℕ) (v : ℕ → CPoly) (m : ℕ) {a r : CPoly} (hr : term n k v m a = some r) :
    eval x r = eval x a * mono (fun j => eval x (v j)) m := by
  induction k generalizing v m a with
  | zero =>
    by_cases h : m = 0 <;> simp [term,h] at hr
    subst r; simp [h,mono_zero]
  | succ k ih =>
    by_cases h : m = 0
    · simp [term,h] at hr; subst r; simp [h,mono_zero]
    · simp only [term,h,ite_false,Option.bind_eq_bind,Option.bind_eq_some_iff] at hr
      obtain ⟨b,hb,hr⟩ := hr
      rw [ih _ _ hr,power_spec x hn _ hb,ChartCalc.Expr.mono_uncons _ m,mul_assoc]

def compose (n k : ℕ) (v : ℕ → CPoly) (p : CPoly) : Option CPoly := do
  let ts ← collect (fun (a,m) => term n k v m [(a,0)]) p
  return sumAll ts

theorem compose_spec {R : Type*} [CommRing R] (x : ℕ → R) {n : ℕ} (hn : x 0^n = 0)
    {k : ℕ} {v : ℕ → CPoly} {p r : CPoly} (hr : compose n k v p = some r) :
    eval x r = eval (fun j => eval x (v j)) p := by
  obtain ⟨ts,ht,he⟩ := Option.bind_eq_some_iff.mp hr
  cases Option.some.inj he
  rw [eval_sumAll]
  clear hr he
  induction p generalizing ts with
  | nil => cases ht; simp
  | cons u p ih =>
    obtain ⟨a,m⟩ := u
    simp only [collect,Option.bind_eq_bind,Option.bind_eq_some_iff,Option.pure_def,Option.some.injEq] at ht
    obtain ⟨v',hv,tl,ht,rfl⟩ := ht
    rw [sumEval_cons,term_spec x hn _ _ _ hv,ih _ ht,eval_cons]
    simp [mono_zero]

/-- Decode only the nonzero powers. Closed indices reduce before evaluation
so a short coefficient identity has its usual ring expression in the kernel. -/
def monValue {R : Type*} [CommRing R] (x : ℕ → R) (i : ℕ) : ℕ → ℕ → R
  | 0, _ => 1
  | k+1, m =>
    if m = 0 then 1 else
    let z := monValue x (i+1) k (m/256)
    if m%256 = 0 then z else if m%256 = 1 then x i*z else x i^(m%256)*z

theorem monValue_spec {R : Type*} [CommRing R] (x : ℕ → R) (i k m : ℕ) (hm : m < 256^k) :
    monValue x i k m = mono (fun j => x (i+j)) m := by
  induction k generalizing i m with
  | zero =>
    have : m = 0 := by simpa using hm
    simp [this,monValue,mono_zero]
  | succ k ih =>
    have ht : m/256 < 256^k := (Nat.div_lt_iff_lt_mul (by decide)).mpr (by simpa [pow_succ] using hm)
    by_cases hz : m = 0
    · simp [hz,monValue,mono_zero]
    · rw [ChartCalc.Expr.mono_uncons]
      have e := ih (i+1) _ ht
      simp only [monValue,hz,ite_false,e,Nat.add_zero]
      have ha : (fun j => x (i+1+j)) = fun j => x (i+(j+1)) := by funext j; congr 1; omega
      rw [ha]
      split_ifs with h h <;> simp [*]

def value {R : Type*} [CommRing R] (x : ℕ → R) (k : ℕ) : CPoly → R
  | [] => 0
  | (a,m)::p => (a : R)*monValue x 0 k m + value x k p

theorem value_spec {R : Type*} [CommRing R] (x : ℕ → R) (k : ℕ) (p : CPoly)
    (hp : p.all (fun t => t.2 < 256^k) = true) : value x k p = eval x p := by
  induction p with
  | nil => simp [value]
  | cons t p ih =>
    obtain ⟨a,m⟩ := t
    obtain ⟨hm,hp⟩ := Bool.and_eq_true_iff.mp hp
    simp only [value,eval_cons,monValue_spec x 0 k m (of_decide_eq_true hm),Nat.zero_add,ih hp]

end
end QS.Cert.Cutoff
