module

public import QS.Proofs.NineRowsGenericFibreCollisionRows

/-! Transport of the finite evaluation programs, including the quotient
coefficients of the division algorithm. The table carriers can differ. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar.Grading
noncomputable section

structure TableMap {D E : Type} (o : TableOps D) (p : TableOps E) (f : D → E) : Prop where
  rat (q : ℚ) : f (o.rat q)=p.rat q
  add (a b : D) : f (o.add a b)=p.add (f a) (f b)
  mul (a b : D) : f (o.mul a b)=p.mul (f a) (f b)

namespace TableMap
variable {D E : Type} {o : TableOps D} {p : TableOps E} {f : D → E}

theorem sum (t : TableMap o p f) (l : List D) : f (o.sum l)=p.sum (l.map f) := by
  induction l with
  | nil => exact t.rat 0
  | cons a l ih => exact (t.add _ _).trans (congrArg (p.add (f a)) ih)

theorem product (t : TableMap o p f) (l : List D) : f (o.product l)=p.product (l.map f) := by
  induction l with
  | nil => exact t.rat 1
  | cons a l ih => exact (t.mul _ _).trans (congrArg (p.mul (f a)) ih)

theorem power (t : TableMap o p f) (v : D) (n : ℕ) : f (tablePower o v n)=tablePower p (f v) n := by
  simp only [tablePower,t.product,List.map_replicate]

theorem packed (t : TableMap o p f) (X : ℕ → D) (s : ℕ) (l : CPoly) :
    f (packedValue o X s l)=packedValue p (f ∘ X) s l := by
  simp only [packedValue,t.sum,List.map_map,Function.comp_def,t.mul,t.product,t.rat,List.map_replicate]

theorem recipe (t : TableMap o p f) (i : Fin 9) (X : ℕ → D) (z h : D) :
    f (familyRecipe o i X z h)=familyRecipe p i (f ∘ X) (f z) (f h) := by
  simp only [familyRecipe,t.sum,List.map_map,Function.comp_def,t.mul,t.packed,t.power]

end TableMap

namespace PivotTrace
variable {A B : Type} [CommRing A] [CommRing B]

def map (f : A →+* B) (p : PivotTrace A) : PivotTrace B :=
  ⟨f p.value,f p.re,f p.im,f p.dv,f p.de,f p.ds⟩

theorem tableMap [Algebra ℚ A] [Algebra ℚ B] (f : A →+* B) (x s t : A) :
    TableMap (ops x s t) (ops (f x) (f s) (f t)) (map f) where
  rat q := by
    have h := DFunLike.congr_fun (Subsingleton.elim (f.comp (algebraMap ℚ A)) (algebraMap ℚ B)) q
    simp [ops,constant,map,show f (algebraMap ℚ A q)=algebraMap ℚ B q from h]
  add p q := by simp [ops,add,map,map_add]
  mul p q := by simp [ops,mul,map,remainder,map_add,map_mul]

theorem map_row [Algebra ℚ A] [Algebra ℚ B] (f : A →+* B) (p : QuadPivot A) (y : ℕ → A) (z h : A) (i : Fin 9) :
    map f (traceRow p y z h i)=traceRow (p.map f) (f ∘ y) (f z) (f h) i := by
  have hx : map f ∘ traceSlots p y = traceSlots (p.map f) (f ∘ y) := by
    funext j
    unfold traceSlots
    split <;> simp [Function.comp_apply,map,QuadPivot.map,coord,vCoord,eCoord,constant, *]
  unfold traceRow
  rw [(tableMap f _ _ _).recipe,hx]
  simp [map,constant,QuadPivot.map,Function.comp_def]

end PivotTrace
end
end QS.NineRowsGenericFibreProof
