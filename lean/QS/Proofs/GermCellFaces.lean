module

public import QS.Proofs.GermCellRowChecks
public import QS.Lib.AffineFaceComparison
public import QS.Lib.LaurentBoundary
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Coefficient extraction at an integral lower bound. The two rational pole
exponents are used for comparisons only. Zero jet coefficients retain their group. -/

@[expose] public section
namespace QS.GermCell
open ChartCalc LaurentBoundary HahnSeries
noncomputable section

def Key.add (a b : Key) : Key := ⟨a.l+b.l, a.p+b.p, a.t+b.t⟩
def Key.zero : Key := ⟨0,0,0⟩

def letterKey (i : ℕ) : Key :=
  if i = 0 then ⟨0,0,1⟩ else if i%4 = 2 then ⟨1,0,0⟩ else if i%4 = 3 then ⟨0,1,0⟩ else .zero

def wordKey (w : List ℕ) : Key := w.foldr (fun i k => (letterKey i).add k) .zero

def Key.index (k : Key) (n e j : ℤ) : ℤ := k.l*e + k.p*j + k.t*n

def fits (r : Row) : Bool := r.all fun g => g.2.all fun t => decide (wordKey t.2 = g.1)

theorem rows_fit (ch : Chart) (eq : Equation) : fits (row ch eq) = true := by
  cases ch <;> cases eq <;> decide +kernel

def exponent (n e : ℤ) : ℚ := -2*e/n

theorem index_exponent (k : Key) {n e j : ℤ} (hn : 0 < n) :
    exponent n (k.index n e j) = k.form.value (exponent n e) (exponent n j) := by
  unfold exponent Key.index Key.form Form.value
  push_cast
  field_simp
  ring

theorem exponent_lt {n e j : ℤ} (hn : 0 < n) : exponent n e < exponent n j ↔ j < e := by
  unfold exponent
  rw [div_lt_div_iff_of_pos_right (by exact_mod_cast hn)]
  constructor <;> intro h
  · exact_mod_cast (show (j : ℚ) < (e : ℚ) by linarith)
  · have : (j : ℚ) < (e : ℚ) := by exact_mod_cast h
    linarith

theorem exponent_injective {n : ℤ} (hn : 0 < n) : Function.Injective (exponent n) := by
  intro i j he
  rcases lt_trichotomy i j with h | h | h
  · exact ((exponent_lt hn).2 h |>.ne he.symm).elim
  · exact h
  · exact ((exponent_lt hn).2 h |>.ne he).elim

structure Point (K : Type*) where
  b : ℚ
  q : ℚ
  X : K
  L : K
  P : K
  param : ℕ → K

def Point.env {K : Type*} [Field K] [CharZero K] (m : Point K) : ℕ → K
  | 0 => m.b | 1 => m.q | 2 => m.X | 3 => m.L | 4 => m.P | i => m.param (i-5)

/-- Evaluate the leading contribution of a jet at a boundary, retaining the zero
contribution of the positive derivatives of bounded x. -/
def leadLetter (b q : Expr) (i : ℕ) : Expr :=
  if i = 0 then .rat 1 else
  match i%4 with
  | 0 => .var (5+(i/4-1))
  | 1 => if i/4 = 0 then .var 2 else .rat 0
  | 2 => (b.neg.pow (i/4)).mul (.var 3)
  | _ => (q.neg.pow (i/4)).mul (.var 4)

def Point.lead {K : Type*} [Field K] [CharZero K] (m : Point K) (i : ℕ) : K :=
  (leadLetter (.var 0) (.var 1) i).value m.env

def Face.select (f : Face) (r : Row) : Row := r.filter fun g => decide (g.1 ∈ f.top)

def FaceSystem {K : Type*} [Field K] [CharZero K] (ch : Chart) (m : Point K) : Prop :=
  ∀ eq, Used ch eq → ∀ f : Face, (∀ g ∈ row ch eq, Dom m.b m.q f g.1) →
    rowValue m.lead (f.select (row ch eq)) = 0

variable {K : Type*} [Field K] [CharZero K] [CharZero (LaurentSeries K)]
variable {κ : K} {x : ℕ → LaurentSeries K} {β : ℕ → K} {n e j : ℤ}

private theorem word_at (hk : κ ≠ 0)
    (hx : ∀ i, At κ (x i) ((letterKey i).index n e j) (β i)) (w : List ℕ) :
    At κ (w.map x).prod ((wordKey w).index n e j) (w.map β).prod := by
  induction w with
  | nil =>
    have h := At.constant κ (1 : K)
    rw [map_one] at h
    simpa [wordKey, Key.zero, Key.index] using h
  | cons i w ih =>
    have ha (a b : Key) : (a.add b).index n e j = a.index n e j + b.index n e j := by
      simp [Key.add, Key.index]; ring
    simpa only [wordKey, List.foldr_cons, List.map_cons, List.prod_cons, ha] using (hx i).mul ih hk

private theorem group_at (hk : κ ≠ 0)
    (hx : ∀ i, At κ (x i) ((letterKey i).index n e j) (β i))
    (k : Key) (ts : Terms) (h : ∀ t ∈ ts, wordKey t.2 = k) :
    At κ (termsValue x ts) (k.index n e j) (termsValue β ts) := by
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
    (hx : ∀ i, At κ (x i) ((letterKey i).index n e j) (β i)) (r : Row) (f : Face)
    (hf : fits r = true) (hd : ∀ g ∈ r, Dom (exponent n e) (exponent n j) f g.1)
    (hz : rowValue x r = 0) : rowValue β (f.select r) = 0 := by
  have hr : At κ (rowValue x r) (f.apex.index n e j) (rowValue β (f.select r)) := by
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
end QS.GermCell
