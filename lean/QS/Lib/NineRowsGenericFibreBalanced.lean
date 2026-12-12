module

public import QS.Lib.RationalTableArithmetic

/-! Balanced summation for the rational coefficient tables. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open TStar.Grading

def gatherPairs {E : Type} (f : E → E → E) : List E → List E
  | a::b::l => f a b :: gatherPairs f l
  | l => l

def balancedRounds {E : Type} (o : TableOps E) : ℕ → List E → E
  | 0,l => o.sum l
  | n+1,a::b::l => balancedRounds o n (gatherPairs o.add (a::b::l))
  | _+1,l => o.sum l

def balancedSum {E : Type} (o : TableOps E) (l : List E) := balancedRounds o l.length l

private theorem pairRelation {E A : Type} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A) :
    ∀ {l : List E} {s : List A}, List.Forall₂ r.rel l s →
      List.Forall₂ r.rel (gatherPairs o.add l) (gatherPairs (·+·) s)
  | [],[],.nil => .nil
  | [_],[_],.cons h .nil => .cons h .nil
  | _::_::l,_::_::s,.cons h (.cons k t) => .cons (r.add h k) (pairRelation r t)

private theorem sumPairs {A : Type} [AddCommMonoid A] : ∀ l : List A, (gatherPairs (·+·) l).sum = l.sum
  | [] => rfl
  | [a] => rfl
  | a::b::l => by rw [gatherPairs,List.sum_cons,sumPairs,List.sum_cons,List.sum_cons,add_assoc]

private theorem roundRelation {E A : Type} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    (n : ℕ) {l : List E} {s : List A} (hl : List.Forall₂ r.rel l s) : r.rel (balancedRounds o n l) s.sum := by
  have sumread {u : List E} {v : List A} (hh : List.Forall₂ r.rel u v) : r.rel (o.sum u) v.sum := by
    induction hh with
    | nil => simpa only [TableOps.sum,List.foldr_nil,List.sum_nil,map_zero] using r.rat 0
    | cons h _ ih => exact r.add h ih
  induction n generalizing l s with
  | zero => exact sumread hl
  | succ n ih =>
    cases hl with
    | nil => exact sumread (.nil : List.Forall₂ r.rel [] [])
    | cons h t =>
      cases t with
      | nil => exact sumread (.cons h .nil)
      | cons k t =>
        rw [balancedRounds,← sumPairs]
        exact ih (pairRelation r (.cons h (.cons k t)))

theorem balanced_read {E A ι : Type} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    (l : List ι) (f : ι → E) (v : ι → A) (hv : ∀ i ∈ l, r.rel (f i) (v i)) :
    r.rel (balancedSum o (l.map f)) (l.map v).sum := by
  apply roundRelation
  induction l with
  | nil => exact .nil
  | cons a l ih => exact .cons (hv a List.mem_cons_self) (ih (fun i hi => hv i (.tail a hi)))

end QS.NineRowsGenericFibreProof
