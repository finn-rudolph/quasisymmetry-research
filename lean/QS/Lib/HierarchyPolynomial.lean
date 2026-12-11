module

public import QS.Lib.HierarchyLaurent
import Mathlib.Tactic.Ring

/-! Substitution and linear elimination in the coefficient ring. A proposed pivot
is accepted only after its multiple of the original equation has been checked. -/

@[expose] public section

namespace QS.Hierarchy.Laurent
open DirectionalJets
variable {α β γ : Type}

def compile [Ord β] [DecidableEq β] (v : α → Poly β) : JetPoly α → Poly β
  | .atom i => v i
  | .coeff c => scalar c
  | .add a b => add (compile v a) (compile v b)
  | .mul a b => mul (compile v a) (compile v b)
  | .neg a => neg (compile v a)

theorem eval_compile [Ord β] [DecidableEq β] (k kb : ℂ) (hk : k ≠ 0) (hb : kb ≠ 0)
    (f : β → ℂ) (v : α → Poly β) (e : JetPoly α) :
    eval k kb f (compile v e) = e.value (fun i => eval k kb f (v i)) := by
  induction e with
  | atom => rfl
  | coeff => exact eval_scalar ..
  | add _ _ ha hb' => exact (eval_add ..).trans (congrArg₂ (·+·) ha hb')
  | mul _ _ ha hb' => exact (eval_mul k kb hk hb ..).trans (congrArg₂ (·*·) ha hb')
  | neg _ ha => exact (eval_neg ..).trans (congrArg Neg.neg ha)

def sumPolys [Ord α] [DecidableEq α] (ps : List (Poly α)) := normal ps.flatten

theorem eval_sumPolys [Ord α] [DecidableEq α] (k kb : ℂ) (f : α → ℂ) (ps : List (Poly α)) :
    eval k kb f (sumPolys ps) = (ps.map (eval k kb f)).sum := by
  rw [sumPolys,eval_normal]
  induction ps with
  | nil => rfl
  | cons a ps ih => simpa [eval] using congrArg (eval k kb f a + ·) ih

/-- Read every required operand, propagating a missing coefficient. -/
def traverse (g : α → Option β) : List α → Option (List β)
  | [] => some []
  | a :: as => do return (← g a) :: (← traverse g as)

theorem traverse_spec {g : α → Option β} {P : α → β → Prop}
    (ok : ∀ a b, g a = some b → P a b) {as : List α} {bs : List β}
    (h : traverse g as = some bs) : List.Forall₂ P as bs := by
  induction as generalizing bs with
  | nil => cases Option.some.inj h; exact .nil
  | cons a as ih =>
    obtain ⟨b,hb,h⟩ := Option.bind_eq_some_iff.mp h
    obtain ⟨cs,hcs,e⟩ := Option.bind_eq_some_iff.mp h
    rw [← Option.some.inj e]
    exact .cons (ok a b hb) (ih hcs)

theorem map_eq_of_forall₂ {f : α → γ} {g : β → γ} {as : List α} {bs : List β}
    (h : List.Forall₂ (fun a b => f a = g b) as bs) : as.map f = bs.map g := by
  induction h <;> simp_all

def prodPolys [Ord α] [DecidableEq α] (ps : List (Poly α)) := ps.foldr mul (scalar 1)

theorem eval_prodPolys [Ord α] [DecidableEq α] (k kb : ℂ) (hk : k ≠ 0) (hb : kb ≠ 0)
    (f : α → ℂ) (ps : List (Poly α)) :
    eval k kb f (prodPolys ps) = (ps.map (eval k kb f)).prod := by
  induction ps with
  | nil => simp [prodPolys]
  | cons a ps ih => exact (eval_mul k kb hk hb ..).trans (congrArg (_ * ·) ih)

def subTerm [Ord β] [DecidableEq β] (v : α → Option (Poly β)) (t : Term α) : Option (Poly β) := do
  let fs ← traverse v t.1.factors
  return mul (single ⟨t.1.k,t.1.kb,t.1.im,[]⟩ t.2) (prodPolys fs)

def subst [Ord β] [DecidableEq β] (v : α → Option (Poly β)) (p : Poly α) : Option (Poly β) := do
  return sumPolys (← traverse (subTerm v) p)

theorem eval_subst [Ord β] [DecidableEq β] (k kb : ℂ) (hk : k ≠ 0) (hb : kb ≠ 0)
    (f : α → ℂ) (g : β → ℂ) (v : α → Option (Poly β))
    (ok : ∀ a b, v a = some b → f a = eval k kb g b) {p : Poly α} {q : Poly β}
    (h : subst v p = some q) : eval k kb f p = eval k kb g q := by
  obtain ⟨es,hes,h⟩ := Option.bind_eq_some_iff.mp h
  cases Option.some.inj h
  rw [eval_sumPolys]
  apply congrArg List.sum
  apply map_eq_of_forall₂ (traverse_spec _ hes)
  intro t r hr
  obtain ⟨fs,hfs,hr⟩ := Option.bind_eq_some_iff.mp hr
  cases Option.some.inj hr
  rw [eval_mul k kb hk hb,eval_single,eval_prodPolys k kb hk hb]
  simp only [tval,mval,List.map_nil,List.prod_nil,mul_one,map_eq_of_forall₂ (traverse_spec ok hfs)]
  ring

/-- The coefficient of the selected unknown must be a nonzero Laurent unit.
The final zero test certifies both the pivot and the residual sign. -/
def solve [Ord α] [DecidableEq α] (v : α) (p : Poly α) : Option (Poly α) := do
  let t ← p.find? (fun t => t.1.factors == [v])
  let inv := single ⟨-t.1.k,-t.1.kb,t.1.im,[]⟩
    (if t.1.im then -t.2⁻¹ else t.2⁻¹)
  let rest := p.filter (fun t => !t.1.factors.contains v)
  let q := neg (mul inv rest)
  if (add (add (indet v) (neg q)) (neg (mul inv p))).isEmpty then some q else none

theorem solve_spec [Ord α] [DecidableEq α] (k kb : ℂ) (hk : k ≠ 0) (hb : kb ≠ 0) (f : α → ℂ)
    {v : α} {p q : Poly α} (zero : eval k kb f p = 0) (h : solve v p = some q) :
    f v = eval k kb f q := by
  obtain ⟨t,_,e⟩ := Option.bind_eq_some_iff.mp h
  let inv : Poly α := single ⟨-t.1.k,-t.1.kb,t.1.im,[]⟩ (if t.1.im then -t.2⁻¹ else t.2⁻¹)
  let r := neg (mul inv (p.filter (fun t => !t.1.factors.contains v)))
  change (if (add (add (indet v) (neg r)) (neg (mul inv p))).isEmpty then some r else none) = some q at e
  split at e <;> try contradiction
  rename_i hy
  rw [← Option.some.inj e]
  have eq := congrArg (eval k kb f) (List.isEmpty_iff.mp hy)
  rw [eval_add,eval_add,eval_neg _ _ _ r,eval_neg _ _ _ (mul inv p),eval_mul k kb hk hb _ inv p,zero,eval_indet,eval_nil] at eq
  simpa only [mul_zero,neg_zero,add_zero,← sub_eq_add_neg,sub_eq_zero] using eq

end QS.Hierarchy.Laurent
