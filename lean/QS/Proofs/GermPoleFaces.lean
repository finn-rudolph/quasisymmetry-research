module

public import QS.Proofs.GermCellLeading
public import QS.Lib.GermPoleComparison
public import QS.Lib.LaurentBoundary
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Coefficient extraction at an integral lower bound. The two rational pole
exponents are used for comparisons only. Zero jet coefficients retain their group. -/

@[expose] public section
namespace QS.GermPole
open ChartCalc LaurentBoundary HahnSeries
open GermCell (exponent exponent_lt exponent_injective)
noncomputable section

def rowValue {K : Type*} [Field K] [CharZero K] (x : ℕ → K) (r : PoleRow) : K :=
  (r.map fun g => GermCell.termsValue x g.2).sum


def PoleKey.add (a b : PoleKey) : PoleKey := ⟨a.x+b.x, a.l+b.l, a.p+b.p, a.t+b.t⟩
def PoleKey.zero : PoleKey := ⟨0,0,0,0⟩

def letterPoleKey (i : ℕ) : PoleKey :=
  if i = 0 then ⟨0,0,0,1⟩ else if i%4 = 1 then ⟨1,0,0,0⟩ else if i%4 = 2 then ⟨0,1,0,0⟩ else if i%4 = 3 then ⟨0,0,1,0⟩ else .zero

def wordPoleKey (w : List ℕ) : PoleKey := w.foldr (fun i k => (letterPoleKey i).add k) .zero

def PoleKey.index (k : PoleKey) (n a e j : ℤ) : ℤ := k.x*a + k.l*e + k.p*j + k.t*n

def fits (r : PoleRow) : Bool := r.all fun g => g.2.all fun t => decide (wordPoleKey t.2 = g.1)

theorem index_exponent (k : PoleKey) {n a e j : ℤ} (hn : 0 < n) :
    exponent n (k.index n a e j) = k.form.value (exponent n a) (exponent n e) (exponent n j) := by
  unfold GermCell.exponent PoleKey.index PoleKey.form Form.value
  push_cast
  field_simp
  ring

structure Point (K : Type*) where
  m : ℚ
  b : ℚ
  q : ℚ
  X : K
  L : K
  P : K
  param : ℕ → K

def Point.env {K : Type*} [Field K] [CharZero K] (m : Point K) : ℕ → K
  | 0 => m.m | 1 => m.b | 2 => m.q | 3 => m.X | 4 => m.L | 5 => m.P | i => m.param (i-6)

/-- Evaluate the leading contribution of a jet at a boundary, retaining the zero
contribution of the positive derivatives of bounded x. -/
def leadLetter (m b q : Expr) (i : ℕ) : Expr :=
  if i = 0 then .rat 1 else
  match i%4 with
  | 0 => .var (6+(i/4-1))
  | 1 => (m.neg.pow (i/4)).mul (.var 3)
  | 2 => (b.neg.pow (i/4)).mul (.var 4)
  | _ => (q.neg.pow (i/4)).mul (.var 5)

def Point.lead {K : Type*} [Field K] [CharZero K] (m : Point K) (i : ℕ) : K :=
  (leadLetter (.var 0) (.var 1) (.var 2) i).value m.env

def Face.select (f : Face) (r : PoleRow) : PoleRow := r.filter fun g => decide (g.1 ∈ f.top)

variable {K : Type*} [Field K] [CharZero K] [CharZero (LaurentSeries K)]
variable {κ : K} {x : ℕ → LaurentSeries K} {β : ℕ → K} {n a e j : ℤ}

private theorem word_at (hk : κ ≠ 0)
    (hx : ∀ i, At κ (x i) ((letterPoleKey i).index n a e j) (β i)) (w : List ℕ) :
    At κ (w.map x).prod ((wordPoleKey w).index n a e j) (w.map β).prod := by
  induction w with
  | nil =>
    have h := At.constant κ (1 : K)
    rw [map_one] at h
    simpa [wordPoleKey, PoleKey.zero, PoleKey.index] using h
  | cons i w ih =>
    have ha (u v : PoleKey) : (u.add v).index n a e j = u.index n a e j + v.index n a e j := by
      simp [PoleKey.add, PoleKey.index]; ring
    simpa only [wordPoleKey, List.foldr_cons, List.map_cons, List.prod_cons, ha] using (hx i).mul ih hk

private theorem group_at (hk : κ ≠ 0)
    (hx : ∀ i, At κ (x i) ((letterPoleKey i).index n a e j) (β i))
    (k : PoleKey) (ts : GermCell.Terms) (h : ∀ t ∈ ts, wordPoleKey t.2 = k) :
    At κ (GermCell.termsValue x ts) (k.index n a e j) (GermCell.termsValue β ts) := by
  induction ts with
  | nil => exact At.zero ..
  | cons t ts ih =>
    have hq : At κ (t.1 : LaurentSeries K) 0 (t.1 : K) := by
      rw [← map_ratCast (C : K →+* LaurentSeries K)]
      exact At.constant _ _
    have hp := (word_at hk hx t.2).mul hq hk
    rw [h t List.mem_cons_self, add_zero] at hp
    exact hp.add (ih (fun u hu => h u (.tail _ hu)))

theorem face_of_row (hk : κ ≠ 0) (hn : 0 < n)
    (hx : ∀ i, At κ (x i) ((letterPoleKey i).index n a e j) (β i)) (r : PoleRow) (f : Face)
    (hf : fits r = true) (hd : ∀ g ∈ r, Dom (exponent n a) (exponent n e) (exponent n j) f g.1)
    (hz : rowValue x r = 0) : rowValue β (f.select r) = 0 := by
  have hr : At κ (rowValue x r) (f.apex.index n a e j) (rowValue β (f.select r)) := by
    clear hz
    induction r with
    | nil => exact At.zero ..
    | cons g r ih =>
      obtain ⟨hg,ht⟩ := Bool.and_eq_true_iff.mp hf
      have hh := ih ht (fun u hu => hd u (.tail _ hu))
      have hp := group_at hk hx g.1 g.2 (fun t h => of_decide_eq_true (List.all_eq_true.mp hg t h))
      have H := hd g List.mem_cons_self
      by_cases hin : g.1 ∈ f.top
      · simp only [Dom, hin, ite_true, ← index_exponent _ hn] at H
        rw [exponent_injective hn H] at hp
        simpa only [Face.select, List.filter_cons, hin, decide_true, ite_true,
          rowValue, List.map_cons, List.sum_cons] using hp.add hh
      · simp only [Dom, hin, ite_false, ← index_exponent _ hn, exponent_lt hn] at H
        simpa only [Face.select, List.filter_cons, hin, decide_false, Bool.false_eq_true, ite_false,
          rowValue, List.map_cons, List.sum_cons, zero_add] using (hp.lower H).add hh
  rw [hz] at hr
  exact hr.unique (At.zero ..) hk

end
end QS.GermPole
