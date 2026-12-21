module

public import FifthCheck
public import ConicFifthValues
import QS.Lib.CertSum
import Mathlib.Tactic.Ring

/-! Interpretation of the sparse, integer contraction in the statement's chart.
The last coordinates of a point can be chosen freely. In particular we need no
advance erasure of the upper source coefficients or the quartic oscillators. -/

@[expose] public section

namespace QS.Fifth.Arithmetic

open Cert Pressure.FifthValues Projected

noncomputable section

/-- Add any number of further, internal variables after the 22 statement variables. -/
def extend (r : PressureProfiles) (A ω U V : ℝ) (x : ℕ → ℝ) (i : ℕ) : ℝ :=
  if i < 22 then point r A ω U V i else x (i-22)

def low (p : CPoly) : Bool := p.all (fun t => Nat.blt t.2 (256^22))

theorem mono_short (x : ℕ → ℝ) {m n : ℕ} (hm : m < 256^n) :
    mono x m = ∏ i ∈ Finset.range n, x i ^ digit m i := by
  rw [mono_eq_prod x (Nat.le_max_left m n)]
  symm
  apply Finset.prod_subset (Finset.range_subset_range.mpr (Nat.le_max_right m n))
  intro i _ hi
  have hn : n ≤ i := le_of_not_gt (fun h => hi (Finset.mem_range.mpr h))
  have hk : m < 256^i := lt_of_lt_of_le hm (Nat.pow_le_pow_right (by decide) hn)
  simp [digit, Nat.div_eq_of_lt hk]

variable (r : PressureProfiles) (A ω U V : ℝ) (x : ℕ → ℝ)

theorem low_eval {p : CPoly} (hp : low p = true) :
    eval (extend r A ω U V x) p = value (point r A ω U V) p := by
  change eval _ p = eval (point r A ω U V) p
  apply congrArg List.sum
  apply List.map_congr_left
  intro t ht
  have hh : t.2 < 256^22 := of_decide_eq_true (List.all_eq_true.mp hp t ht)
  simp only [mono_short _ hh]
  exact congrArg (fun z : ℝ => (t.1 : ℝ) * z) (Finset.prod_congr rfl (fun i hi => by
    rw [extend, ite_eq_left (Finset.mem_range.mp hi)]))

theorem weight_mono (m i j l : ℕ)
    (h : m < 256^5 ∧ digit m 0 = i ∧ digit m 1 = 0 ∧ digit m 2 = j ∧
      digit m 3 = 0 ∧ digit m 4 = l) :
    mono (extend r A ω U V x) m = A^i * ω^j * r.I₂^l := by
  obtain ⟨hm,h0,h1,h2,h3,h4⟩ := h
  rw [mono_short _ hm]
  simp only [Finset.prod_range_succ, Finset.prod_range_zero, h0, h1, h2, h3, h4,
    pow_zero, one_mul, mul_one]
  rfl

abbrev Products := List (CPoly × CPoly)

def dot (y : ℕ → ℝ) (ts : Products) : ℝ :=
  (ts.map (fun t => eval y t.1 * eval y t.2)).sum

theorem dot_nil (y : ℕ → ℝ) : dot y [] = 0 := by simp [dot]

theorem dot_cons (y : ℕ → ℝ) (p q : CPoly) (ts : Products) :
    dot y ((p,q) :: ts) = eval y p * eval y q + dot y ts := by simp [dot]

def check (ts : Products) (D : ℤ) (p : CPoly) : Bool :=
  checkProducts (ts.map fun t => [t.1,t.2]) (shiftP D 0 p)

theorem check_ok (hA : A ≠ 0) (hω : ω ≠ 0) (ts : Products) (D : ℤ) (p : CPoly)
    (h : check ts D p = true) (hp : low p = true) :
    dot (extend r A ω U V x) ts = (D : ℝ) * value (point r A ω U V) p := by
  let y := extend r A ω U V x
  have h01 : y 0 * y 1 = 1 := mul_inv_cancel₀ hA
  have h23 : y 2 * y 3 = 1 := mul_inv_cancel₀ hω
  have e := checkProducts_sound y (ts.map fun t : CPoly × CPoly => [t.1,t.2]) (shiftP D 0 p) h h01 h23
  have h0 : ∀ t ∈ p, ∀ i, digit 0 i + digit t.2 i < 256 := by
    intro t _ i
    rw [digit_zero_left, zero_add]
    exact digit_lt _ _
  rw [eval_shiftP y D 0 p h0, mono_zero, mul_one, low_eval r A ω U V x hp] at e
  simpa only [dot, List.map_map, Function.comp_def, List.map_cons, List.map_nil,
    List.prod_cons, List.prod_nil, mul_one] using e

end

end QS.Fifth.Arithmetic

#print axioms QS.Fifth.Arithmetic.check_ok
