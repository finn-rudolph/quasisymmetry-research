module

public import QS.Lib.GroupedLaurentPolynomial
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A positive rational combination of signed affine inequalities certifies that
a given group lies strictly below, or ties, the proposed top of a polynomial. -/

@[expose] public section
namespace QS.GermCell

structure Form where
  l : ℚ
  p : ℚ
  c : ℚ
  deriving DecidableEq, Inhabited

def Form.value (v : Form) (b q : ℚ) := v.l*b + v.p*q + v.c
def Form.zero : Form := ⟨0,0,0⟩
def Form.add (u v : Form) : Form := ⟨u.l+v.l, u.p+v.p, u.c+v.c⟩
def Form.scale (s : ℚ) (v : Form) : Form := ⟨s*v.l, s*v.p, s*v.c⟩
def Form.sub (u v : Form) : Form := ⟨u.l-v.l, u.p-v.p, u.c-v.c⟩

def Key.form (k : Key) : Form := ⟨k.l, k.p, -2*k.t⟩

structure Inequality where
  v : Form
  strict : Bool
  deriving DecidableEq, Inhabited

def Inequality.Holds (b q : ℚ) (h : Inequality) : Prop :=
  0 ≤ h.v.value b q ∧ (h.strict = true → 0 < h.v.value b q)

def Inequality.zero : Inequality := ⟨Form.zero, false⟩
def Inequality.add (h k : Inequality) : Inequality := ⟨h.v.add k.v, h.strict || k.strict⟩
def Inequality.scale (s : ℚ) (h : Inequality) : Inequality :=
  if 0 < s then ⟨h.v.scale s, h.strict⟩ else .zero

theorem Inequality.zero_holds (b q : ℚ) : Holds b q .zero := by
  simp [Holds, zero, Form.zero, Form.value]

theorem Inequality.add_holds {b q : ℚ} {u v : Inequality} (hu : Holds b q u) (hv : Holds b q v) :
    Holds b q (u.add v) := by
  have he : (u.v.add v.v).value b q = u.v.value b q + v.v.value b q := by
    unfold Form.value Form.add; ring
  refine ⟨he ▸ add_nonneg hu.1 hv.1, ?_⟩
  intro h
  change _ || _ = true at h
  rw [Bool.or_eq_true] at h
  change 0 < (u.v.add v.v).value b q
  rw [he]
  exact h.elim (fun i => add_pos_of_pos_of_nonneg (hu.2 i) hv.1)
    (fun i => add_pos_of_nonneg_of_pos hu.1 (hv.2 i))

theorem Inequality.scale_holds {b q : ℚ} (s : ℚ) {v : Inequality} (hv : Holds b q v) :
    Holds b q (v.scale s) := by
  unfold scale
  split
  next hs =>
    have he : (v.v.scale s).value b q = s*v.v.value b q := by unfold Form.value Form.scale; ring
    exact ⟨he ▸ mul_nonneg hs.le hv.1, fun h => he ▸ mul_pos hs (hv.2 h)⟩
  next => exact zero_holds ..

abbrev Witness := List (ℕ × ℚ)

def combination (basis : List Inequality) : Witness → Inequality
  | [] => .zero
  | (i,s)::w => (((basis[i]?).getD .zero).scale s).add (combination basis w)

def InCell (b q : ℚ) (basis : List Inequality) := ∀ v ∈ basis, v.Holds b q

theorem combination_holds {b q : ℚ} {basis : List Inequality} (h : InCell b q basis) (w : Witness) :
    (combination basis w).Holds b q := by
  induction w with
  | nil => exact Inequality.zero_holds ..
  | cons a w ih =>
    apply Inequality.add_holds _ ih
    apply Inequality.scale_holds
    cases he : basis[a.1]? with
    | none => exact Inequality.zero_holds ..
    | some v => exact h v (List.mem_of_getElem? he)

structure Face where
  apex : Key
  top : List Key
  comparisons : List (Witness × Witness)

def Dom (b q : ℚ) (f : Face) (k : Key) : Prop :=
  if k ∈ f.top then k.form.value b q = f.apex.form.value b q
  else k.form.value b q < f.apex.form.value b q

def checkComparison (basis : List Inequality) (f : Face) (k : Key) (w : Witness × Witness) : Bool :=
  let a := combination basis w.1
  decide (a.v = f.apex.form.sub k.form) &&
    if k ∈ f.top then decide ((combination basis w.2).v = k.form.sub f.apex.form)
    else a.strict

def checkComparisons (basis : List Inequality) (f : Face) :
    List Key → List (Witness × Witness) → Bool
  | [], [] => true
  | k::ks, w::ws => checkComparison basis f k w && checkComparisons basis f ks ws
  | _, _ => false

def Face.check (basis : List Inequality) (f : Face) (r : Row) : Bool :=
  checkComparisons basis f (r.map Prod.fst) f.comparisons

theorem checkComparison_sound {b q : ℚ} {basis : List Inequality} (h : InCell b q basis)
    {f : Face} {k : Key} {w : Witness × Witness} (hc : checkComparison basis f k w = true) :
    Dom b q f k := by
  have subval (a d : Form) : (a.sub d).value b q = a.value b q - d.value b q := by
    unfold Form.sub Form.value; ring
  have ha := combination_holds h w.1
  obtain ⟨hf,hr⟩ := Bool.and_eq_true_iff.mp hc
  have he := of_decide_eq_true hf
  have hv := ha.1
  rw [he, subval] at hv
  unfold Dom
  split
  next ht =>
    simp only [ht, ite_true, decide_eq_true_eq] at hr
    have hw := (combination_holds h w.2).1
    rw [hr, subval] at hw
    linarith
  next ht =>
    simp only [ht, ite_false] at hr
    have hw := ha.2 hr
    rw [he, subval] at hw
    linarith

theorem Face.dominates {b q : ℚ} {basis : List Inequality} (h : InCell b q basis)
    {f : Face} {r : Row} (hc : f.check basis r = true) :
    ∀ g ∈ r, Dom b q f g.1 := by
  have aux {ks ws} (hk : checkComparisons basis f ks ws = true) : ∀ k ∈ ks, Dom b q f k := by
    induction ks generalizing ws with
    | nil => simp
    | cons k ks ih =>
      cases ws with
      | nil => contradiction
      | cons w ws =>
        obtain ⟨h0,h1⟩ := Bool.and_eq_true_iff.mp hk
        simpa only [List.forall_mem_cons] using And.intro (checkComparison_sound h h0) (ih h1)
  exact fun g hg => aux hc _ (List.mem_map_of_mem hg)

open ChartCalc

structure FaceTerm where
  eq : Equation
  face : Face
  cofactor : Expr

structure Leaf where
  basis : List Inequality
  bSub : Expr
  qSub : Expr
  terms : List FaceTerm
  guard : Expr
  target : Expr

end QS.GermCell
