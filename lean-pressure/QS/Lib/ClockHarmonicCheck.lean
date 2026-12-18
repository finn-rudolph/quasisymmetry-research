module

public import QS.Lib.ClockHarmonicJets
public import QS.Lib.RowLiftAltLaurent
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Two uses of the same Laurent checker. For a harmonic coefficient
it checks the displayed integer row against the readout on the conic.
For an elimination step it checks an explicit sum of multiples of earlier
rows. Besides nonzero integers the only divisions are by n and A. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Harmonic

open Cert ActiveClock Packed RowLiftAlt

noncomputable section

def params (u : Curve) (U : ℂ) : ℕ → ℂ
  | 0 => u.n
  | i+1 => param u U (i+1)

def Guards (x : ℕ → ℂ) := x 0 * x 1 = 1 ∧ x 2 * x 32 = 1

theorem guards {u : Curve} (hp : 1 < u.meanAt) (U : ℂ) : Guards (params u U) :=
  ⟨mul_inv_cancel₀ u.nn,mul_inv_cancel₀
    (Complex.ofReal_ne_zero.mpr (lt_trans zero_lt_one hp).ne')⟩

abbrev Terms := List (CPoly × CPoly)

def test (p : Terms) := checkLaurent 0 1 2 32 64 64 (p.map fun a => ((32,32),a))

theorem test_ok {x : ℕ → ℂ} (hx : Guards x) {p : Terms} (h : test p = true) :
    (p.map fun a => eval x a.1 * eval x a.2).sum = 0 := by
  have he := checkLaurent_sound x (ik := 0) (iki := 1) (inu := 2) (ini := 32)
    (by decide) (by decide) (by decide) (by decide) hx.1 hx.2 (S := 64) (T := 64)
    (p.map fun a => ((32,32),a)) h
  rw [List.map_map] at he
  exact he

def numP (a : ℤ) : CPoly := [(a,0)]

theorem numP_val (x : ℕ → ℂ) (a : ℤ) : eval x (numP a) = a := by
  simp [numP,mono_zero]

/-- Evaluate at n instead of n/2 by multiplying through by 2^32. -/
def boost (p : CPoly) : CPoly :=
  p.map fun a => (a.1 * (2:ℤ)^(32 - digit a.2 0),a.2)

theorem boost_ok (u : Curve) (U : ℂ) {p : CPoly}
    (h : p.all (fun a => Nat.ble (digit a.2 0) 32) = true) :
    eval (params u U) (boost p) = 2^32 * eval (param u U) p := by
  induction p with
  | nil => simp [boost]
  | cons a p ih =>
    obtain ⟨ha,hp⟩ := Bool.and_eq_true_iff.mp h
    have hs : digit a.2 0 ≤ 32 := Nat.le_of_ble_eq_true ha
    rw [show boost (a::p) = _ :: boost p from rfl,eval_cons,ih hp,eval_cons,mul_add]
    congr 1
    rw [mono_head,mono_head (param u U)]
    dsimp only [params,param]
    push_cast
    rw [show (2:ℂ)^32 = 2^(32-digit a.2 0)*2^(digit a.2 0) by
      rw [← pow_add,Nat.sub_add_cancel hs],div_pow]
    field_simp

/-- Raw integer polynomials for the selected coefficients. The first
index is 32+d/2, and the second is the exponent of S. -/
abbrev Panel := List (ℕ × ℕ × ℕ × CPoly)

def agree (p : Packed) (scale : ℕ) (e : ℕ × ℕ × ℕ × CPoly) : Bool :=
  let q := read (flatten p).terms e.1 e.2.1
  Nat.ble e.2.1 1 && q.all (fun a => Nat.ble (digit a.2 0) 32) &&
    test [(numP (e.2.2.1:ℤ),boost q),(numP (-(scale:ℤ)*2^32),e.2.2.2)]

def comparePanel (p : Packed) (scale : ℕ) (l : Panel) : Bool :=
  verified p && Nat.blt 0 scale && l.all (agree p scale)

def Zeros (x : ℕ → ℂ) (l : List CPoly) := ∀ p ∈ l, eval x p = 0
def equations (l : Panel) : List CPoly := l.map fun e => e.2.2.2

theorem compare_ok {u : Curve} {U b : ℂ} (hc : u.Conic b) (hp : 1 < u.meanAt)
    {p : Packed} (he : Gives (point u U) p 0) {scale : ℕ} {l : Panel}
    (h : comparePanel p scale l = true) :
    Zeros (params u U) (equations l) := by
  obtain ⟨hh,hf⟩ := Bool.and_eq_true_iff.mp h
  obtain ⟨hv,hs⟩ := Bool.and_eq_true_iff.mp hh
  have hn : (scale:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.blt_eq.mp hs).ne'
  intro q hq
  obtain ⟨e,hl,rfl⟩ := List.mem_map.mp hq
  have ht := List.all_eq_true.mp hf _ hl
  simp only [agree,Bool.and_eq_true] at ht
  have hz := projection hc (X := param u U) rfl hv he e.1 e.2.1
    (Nat.le_of_ble_eq_true ht.1.1)
  have heq := test_ok (guards hp U) ht.2
  simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,numP_val,
    boost_ok u U ht.1.2,hz,mul_zero,zero_add,add_zero] at heq
  apply (mul_eq_zero.mp heq).resolve_left
  push_cast
  exact mul_ne_zero (neg_ne_zero.mpr hn) (by norm_num)

theorem Zeros.append {x : ℕ → ℂ} {a b : List CPoly} (h : Zeros x a) (k : Zeros x b) :
    Zeros x (a++b) :=
  fun p hp => (List.mem_append.mp hp).elim (h p) (k p)

/-- A signed integer times the target plus a sum of multiples of
earlier equations. Indices are in chronological order. -/
abbrev Step := ℤ × CPoly × List (ℕ × CPoly)

def combine (l : List CPoly) (s : Step) : Terms :=
  (numP s.1, s.2.1) :: s.2.2.map fun a => (a.2,l.getD a.1 [])

def run (l : List CPoly) : List Step → Bool
  | [] => false
  | s::ss => (!intIsZero s.1) && test (combine l s) &&
      (if ss.isEmpty then decide (s.2.1 = numP 1) else run (l ++ [s.2.1]) ss)

theorem derive {x : ℕ → ℂ} (hx : Guards x) {l : List CPoly} (h : Zeros x l)
    {s : Step} (hn : (!intIsZero s.1) = true) (hc : test (combine l s) = true) :
    eval x s.2.1 = 0 := by
  have he : s.1 ≠ 0 := by intro hz; rw [hz] at hn; contradiction
  have hz (j : ℕ) : eval x (l.getD j []) = 0 := by
    unfold List.getD
    by_cases hj : j < l.length
    · rw [List.getElem?_eq_getElem hj,Option.getD_some]
      exact h _ (List.getElem_mem hj)
    rw [List.getElem?_eq_none (by omega),Option.getD_none,eval_nil]
  have ht := test_ok hx hc
  simp only [combine,List.map_cons,List.map_map,Function.comp_def,List.sum_cons,
    numP_val,hz,mul_zero,List.map_const',List.sum_replicate,smul_zero,add_zero] at ht
  exact (mul_eq_zero.mp ht).resolve_left (Int.cast_ne_zero.mpr he)

theorem impossible {x : ℕ → ℂ} (hx : Guards x) {l : List CPoly}
    (h : Zeros x l) {s : List Step} (hc : run l s = true) : False := by
  induction s generalizing l with
  | nil => contradiction
  | cons a s ih =>
    rw [run] at hc
    obtain ⟨ha,hs⟩ := Bool.and_eq_true_iff.mp hc
    obtain ⟨hn,ht⟩ := Bool.and_eq_true_iff.mp ha
    have hz := derive hx h hn ht
    split at hs
    · rw [of_decide_eq_true hs,numP_val,Int.cast_one] at hz
      exact one_ne_zero hz
    · exact ih (h.append (by simpa [Zeros] using hz)) hs

end
end QS.ClockCurve.Curve.Harmonic
