module

public import QS.Lib.ChartFraction
public import QS.Defs.TStarTerms
import Mathlib.Data.Rat.Cast.CharZero
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Substitution of symbolic Laurent fractions into a Bishop jet row or a chart term table. -/

@[expose] public section

namespace QS.ChartCalc

open Cert TStar

inductive Expr where
  | var (i : ℕ)
  | invVar (i : ℕ)
  | rat (q : ℚ)
  | add (a b : Expr)
  | mul (a b : Expr)
  | neg (a : Expr)
  | pow (a : Expr) (n : ℕ)
  deriving Inhabited

namespace Expr

noncomputable section

def value {F : Type*} [Field F] [CharZero F] (x : ℕ → F) : Expr → F
  | .var i => x i
  | .invVar i => (x i)⁻¹
  | .rat q => (q : F)
  | .add a b => a.value x + b.value x
  | .mul a b => a.value x * b.value x
  | .neg a => -a.value x
  | .pow a n => a.value x ^ n

def compile (B : ℕ) : Expr → Option Frac
  | .var i => some (.letter i)
  | .invVar i => if digit B i = 0 then none else some ⟨[(1, B - 256 ^ i)], 1, 1⟩
  | .rat q => some ⟨if q.num == 0 then [] else [(q.num, 0)], q.den, 0⟩
  | .add a b => do Frac.add B (← a.compile B) (← b.compile B)
  | .mul a b => do Frac.mul (← a.compile B) (← b.compile B)
  | .neg a => do return (← a.compile B).neg
  | .pow a n => do (← a.compile B).pow n

theorem compile_spec {F : Type*} [Field F] [CharZero F] (x : ℕ → F) {B : ℕ}
    (hB : mono x B ≠ 0) (e : Expr) {p : Frac} (hp : e.compile B = some p) :
    p.Represents x B (e.value x) := by
  induction e generalizing p with
  | var i =>
    cases Option.some.inj hp
    exact Frac.represents_letter x B i
  | invVar i =>
    simp only [compile] at hp
    split at hp
    · contradiction
    · rename_i hd
      cases Option.some.inj hp
      have he := mono_sub_unit x hd
      have hi : x i ≠ 0 := right_ne_zero_of_mul (he ▸ hB)
      exact ⟨Nat.zero_lt_one, by simp [value, he]; field_simp⟩
  | rat q =>
    cases Option.some.inj hp
    refine ⟨q.den_pos, ?_⟩
    simp only [value, Rat.cast_def, pow_zero, mul_one]
    split <;> rename_i h
    · simp [beq_iff_eq.mp h]
    · simp [mono_zero, Nat.cast_ne_zero.mpr q.den_ne_zero]
  | add a b ha hb =>
    obtain ⟨p₁, h₁, h⟩ := Option.bind_eq_some_iff.mp hp
    obtain ⟨p₂, h₂, h⟩ := Option.bind_eq_some_iff.mp h
    exact (ha h₁).add (hb h₂) h
  | mul a b ha hb =>
    obtain ⟨p₁, h₁, h⟩ := Option.bind_eq_some_iff.mp hp
    obtain ⟨p₂, h₂, h⟩ := Option.bind_eq_some_iff.mp h
    exact (ha h₁).mul (hb h₂) h
  | neg a ha =>
    obtain ⟨p₁, h₁, h⟩ := Option.bind_eq_some_iff.mp hp
    cases Option.some.inj h
    exact (ha h₁).neg
  | pow a n ha =>
    obtain ⟨p₁, h₁, h⟩ := Option.bind_eq_some_iff.mp hp
    exact (ha h₁).pow n h

def zeroCheck (B : ℕ) (e : Expr) : Bool :=
  match e.compile B with
  | none => false
  | some p => p.num.isEmpty

theorem value_zero_of_check {F : Type*} [Field F] [CharZero F] (x : ℕ → F) {B : ℕ} (hB : mono x B ≠ 0)
    (e : Expr) (h : e.zeroCheck B = true) : e.value x = 0 := by
  unfold zeroCheck at h
  split at h
  · contradiction
  · rename_i p hp
    exact (compile_spec x hB e hp).eq_zero hB h

/-- Pair neighbouring terms before adding the sums. This keeps the intermediate merges balanced. -/
def pairSum : List Expr → List Expr
  | a :: b :: es => a.add b :: pairSum es
  | es => es

def sumAux : ℕ → List Expr → Expr
  | 0, es => es.foldr .add (.rat 0)
  | _ + 1, [] => .rat 0
  | _ + 1, [a] => a
  | n + 1, a :: b :: es => sumAux n (a.add b :: pairSum es)

def sum (es : List Expr) : Expr := sumAux es.length es

private theorem pairSum_value {F : Type*} [Field F] [CharZero F] (x : ℕ → F) :
    ∀ es, ((pairSum es).map (value x)).sum = (es.map (value x)).sum
  | [] => rfl
  | [a] => rfl
  | a :: b :: es => by simp [pairSum, value, pairSum_value x es, add_assoc]

theorem sum_value {F : Type*} [Field F] [CharZero F] (x : ℕ → F) (es : List Expr) :
    (sum es).value x = (es.map (value x)).sum := by
  suffices ∀ n, ∀ as : List Expr, (sumAux n as).value x = (as.map (value x)).sum from this _ _
  intro n
  induction n with
  | zero =>
    intro as
    induction as with
    | nil => simp [sumAux, value]
    | cons a as ih => simpa [sumAux, value] using congrArg (a.value x + ·) ih
  | succ n ih =>
    rintro (_ | ⟨a, _ | ⟨b, as⟩⟩)
    · simp [sumAux, value]
    · simp [sumAux]
    · simp [sumAux, ih, value, pairSum_value, add_assoc]

/-- Decode the base-256 exponents with a fixed fuel; an out-of-range code is rejected
by the input bound in the evaluation lemma. -/
def rawMon (z : ℕ → Expr) : ℕ → ℕ → Expr
  | 0, _ => .rat 1
  | n + 1, m =>
    if m = 0 then .rat 1 else
      let tail := rawMon (fun i => z (i + 1)) n (m / 256)
      if m % 256 = 0 then tail else .mul (.pow (z 0) (m % 256)) tail

private theorem mono_uncons {F : Type*} [CommMonoid F] (x : ℕ → F) (m : ℕ) :
    mono x m = x 0 ^ (m % 256) * mono (fun i => x (i + 1)) (m / 256) := by
  rw [mono_eq_prod x (Nat.le_succ m), Finset.prod_range_succ', digit_zero,
    mono_eq_prod (fun i => x (i + 1)) (Nat.div_le_self m 256)]
  simp [digit_succ, mul_comm]

theorem rawMon_value {F : Type*} [Field F] [CharZero F] (x : ℕ → F) (z : ℕ → Expr)
    (n m : ℕ) (h : m < 256 ^ n) :
    (rawMon z n m).value x = mono (fun i => (z i).value x) m := by
  induction n generalizing z m with
  | zero =>
    have : m = 0 := by simpa using h
    simp [this, rawMon, value, mono_zero]
  | succ n ih =>
    by_cases hz : m = 0
    · simp [hz, rawMon, value, mono_zero]
    have hd : m / 256 < 256 ^ n := (Nat.div_lt_iff_lt_mul (by decide)).mpr (by simpa [pow_succ] using h)
    rw [mono_uncons]
    by_cases he : m % 256 = 0 <;> simp [rawMon, hz, he, value, ih _ _ hd]

def raw (z : ℕ → Expr) (n : ℕ) (p : CPoly) (d : ℕ) : Expr :=
  .mul (.rat (1 / (d : ℚ))) (sum (p.map fun (c, m) => .mul (.rat c) (rawMon z n m)))

theorem raw_value {F : Type*} [Field F] [CharZero F] (x : ℕ → F) (z : ℕ → Expr)
    (n : ℕ) (p : CPoly) (d : ℕ) (hp : p.all (fun t => t.2 < 256 ^ n) = true) :
    (raw z n p d).value x = eval (fun i => (z i).value x) p / d := by
  simp only [raw, value, sum_value, List.map_map, Rat.cast_div, Rat.cast_one, Rat.cast_natCast]
  rw [one_div, div_eq_inv_mul]
  congr 1
  apply congrArg List.sum
  refine List.map_congr_left fun t ht => ?_
  simp [value, rawMon_value _ _ _ _ (of_decide_eq_true (List.all_eq_true.mp hp _ ht)), Function.comp_def]

def chartMon (z : Fin 24 → Expr) (m : ℕ) : Expr :=
  ((factors m).map z).foldr .mul (.rat 1)

def chart (z : Fin 24 → Expr) (t : TermTable) : Expr :=
  .mul (.rat t.scale) (sum (t.chunks.map fun chunk =>
    sum (chunk.map fun (c,m) => .mul (.rat c) (chartMon z m))))

theorem chart_value {F : Type*} [Field F] [CharZero F] (x : ℕ → F) (z : Fin 24 → Expr) (t : TermTable) :
    (chart z t).value x = t.eval (fun i => (z i).value x) := by
  have prod (as : List Expr) : (as.foldr Expr.mul (rat 1)).value x = (as.map (value x)).prod := by
    induction as with
    | nil => simp [value]
    | cons a as ih => simp [value, ih]
  simp [chart, chartMon, sum_value, value, TermTable.eval, TermTable.numerator, prod, List.map_map,
    Function.comp_def]

end
end Expr
end QS.ChartCalc
