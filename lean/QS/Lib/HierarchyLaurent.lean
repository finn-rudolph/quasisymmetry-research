module

public import QS.Lib.JetPolynomial
public import QS.Lib.HierarchyMerge
import Mathlib.Tactic.Ring

/-! Sparse Laurent arithmetic for the hierarchy. The two curvature exponents
are signed. The imaginary unit has exponent zero or one. The other factors
are an ordered list with repetitions. All normalization preserves evaluation. -/

@[expose] public section

namespace QS.Hierarchy.Laurent

structure Mon (α : Type) where
  k : ℤ
  kb : ℤ
  im : Bool
  factors : List α
  deriving DecidableEq, Ord, Repr, Inhabited

abbrev Term (α : Type) := Mon α × ℚ
abbrev Poly (α : Type) := List (Term α)

variable {α : Type}

def unitMon : Mon α := ⟨0,0,false,[]⟩
def single (m : Mon α) (c : ℚ) : Poly α := if c == 0 then [] else [(m,c)]
def scalar (c : ℚ) : Poly α := single unitMon c
def indet (a : α) : Poly α := [(⟨0,0,false,[a]⟩,1)]
def curvature (b : Bool) (z : ℤ) : Poly α :=
  [(if b then ⟨0,z,false,[]⟩ else ⟨z,0,false,[]⟩,1)]
def imaginary : Poly α := [(⟨0,0,true,[]⟩,1)]

noncomputable def mval (k kb : ℂ) (f : α → ℂ) (m : Mon α) : ℂ :=
  k^m.k * kb^m.kb * (if m.im then Complex.I else 1) * (m.factors.map f).prod

noncomputable def tval (k kb : ℂ) (f : α → ℂ) (t : Term α) : ℂ :=
  (t.2 : ℂ) * mval k kb f t.1

noncomputable def eval (k kb : ℂ) (f : α → ℂ) (p : Poly α) : ℂ :=
  (p.map (tval k kb f)).sum

@[simp] theorem eval_nil (k kb : ℂ) (f : α → ℂ) : eval k kb f [] = 0 := rfl

@[simp] theorem eval_cons (k kb : ℂ) (f : α → ℂ) (t : Term α) (p : Poly α) :
    eval k kb f (t :: p) = tval k kb f t + eval k kb f p := rfl

theorem eval_single (k kb : ℂ) (f : α → ℂ) (m : Mon α) (c : ℚ) :
    eval k kb f (single m c) = c * mval k kb f m := by
  by_cases h : c = 0 <;> simp [single,h,tval]

@[simp] theorem eval_scalar (k kb : ℂ) (f : α → ℂ) (c : ℚ) :
    eval k kb f (scalar c) = c := by simp [scalar,eval_single,mval,unitMon]

@[simp] theorem eval_indet (k kb : ℂ) (f : α → ℂ) (a : α) :
    eval k kb f (indet a) = f a := by simp [indet,tval,mval]

@[simp] theorem eval_curvature (k kb : ℂ) (f : α → ℂ) (b : Bool) (z : ℤ) :
    eval k kb f (curvature b z) = (if b then kb else k)^z := by
  cases b <;> simp [curvature,tval,mval]

@[simp] theorem eval_imaginary (k kb : ℂ) (f : α → ℂ) :
    eval k kb f imaginary = Complex.I := by simp [imaginary,tval,mval]

def combine [DecidableEq α] (t : Term α) (p : Poly α) : Poly α :=
  match p with
  | [] => single t.1 t.2
  | v :: vs =>
    if t.1 = v.1 then
      let c := t.2 + v.2
      if c == 0 then vs else (t.1,c) :: vs
    else if t.2 == 0 then p else t :: p

private theorem eval_combine [DecidableEq α] (k kb : ℂ) (f : α → ℂ) (t : Term α) (p : Poly α) :
    eval k kb f (combine t p) = tval k kb f t + eval k kb f p := by
  cases p with
  | nil => simp [combine,eval_single,tval]
  | cons v vs =>
    by_cases h : t.1 = v.1
    · by_cases hc : t.2 + v.2 = 0
      · have eq : (t.2 : ℂ) + (v.2 : ℂ) = 0 := by exact_mod_cast hc
        simp [combine,h,hc,tval,← add_assoc,← add_mul,eq]
      · simp [combine,h,hc,tval,add_mul,add_assoc]
    · by_cases hc : t.2 = 0 <;> simp [combine,h,hc,tval]

def collect [DecidableEq α] (p : Poly α) := p.foldr combine []

theorem eval_collect [DecidableEq α] (k kb : ℂ) (f : α → ℂ) (p : Poly α) :
    eval k kb f (collect p) = eval k kb f p := by
  induction p with
  | nil => rfl
  | cons t p ih => exact (eval_combine k kb f t (collect p)).trans (congrArg (_ + ·) ih)

def before [Ord α] (a b : Term α) : Bool := (compare a.1 b.1).isLE

def normal [Ord α] [DecidableEq α] (p : Poly α) := collect (sort before p)

theorem eval_normal [Ord α] [DecidableEq α] (k kb : ℂ) (f : α → ℂ) (p : Poly α) :
    eval k kb f (normal p) = eval k kb f p :=
  (eval_collect ..).trans (((sort_perm before p).map (tval k kb f)).sum_eq)

def add [Ord α] [DecidableEq α] (a b : Poly α) := collect (merge before a b)

theorem eval_add [Ord α] [DecidableEq α] (k kb : ℂ) (f : α → ℂ) (a b : Poly α) :
    eval k kb f (add a b) = eval k kb f a + eval k kb f b := by
  rw [add,eval_collect]
  exact ((merge_perm before a b).map (tval k kb f)).sum_eq.trans (by simp [eval])

def neg (p : Poly α) : Poly α := p.map fun t => (t.1,-t.2)

theorem eval_neg (k kb : ℂ) (f : α → ℂ) (p : Poly α) :
    eval k kb f (neg p) = -eval k kb f p := by
  induction p with
  | nil => simp [neg]
  | cons t ts ih => simp [neg,tval,← ih,add_comm]

def mulTerm [Ord α] (a b : Term α) : Term α :=
  (⟨a.1.k+b.1.k,a.1.kb+b.1.kb,xor a.1.im b.1.im,
    merge (fun u v => (compare u v).isLE) a.1.factors b.1.factors⟩,
   if a.1.im && b.1.im then -(a.2*b.2) else a.2*b.2)

theorem tval_mulTerm [Ord α] (k kb : ℂ) (hk : k ≠ 0) (hb : kb ≠ 0) (f : α → ℂ) (a b : Term α) :
    tval k kb f (mulTerm a b) = tval k kb f a * tval k kb f b := by
  have e := ((merge_perm (fun u v => (compare u v).isLE) a.1.factors b.1.factors).map f).prod_eq
  cases ha : a.1.im <;> cases hc : b.1.im <;>
    simp [mulTerm,tval,mval,ha,hc,e,zpow_add₀ hk,zpow_add₀ hb] <;>
    ring_nf <;> norm_num [Complex.I_sq] <;> ring

def mul [Ord α] [DecidableEq α] (a b : Poly α) : Poly α :=
  normal (a.flatMap fun u => b.map (mulTerm u))

theorem eval_mul [Ord α] [DecidableEq α] (k kb : ℂ) (hk : k ≠ 0) (hb : kb ≠ 0)
    (f : α → ℂ) (a b : Poly α) :
    eval k kb f (mul a b) = eval k kb f a * eval k kb f b := by
  rw [mul,eval_normal]
  induction a with
  | nil => simp
  | cons t ts ih =>
    simp only [List.flatMap_cons,eval_cons,add_mul]
    rw [← ih]
    simp [eval,List.map_map,Function.comp_def,tval_mulTerm _ _ hk hb,List.sum_map_mul_left]

end QS.Hierarchy.Laurent
