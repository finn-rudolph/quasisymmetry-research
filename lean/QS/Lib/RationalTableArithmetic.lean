module

public import QS.Lib.VelocityChargedRows
public import QS.Lib.CertPlaceArithmetic
import Mathlib.Tactic.Ring

/-! Evaluate a word table in rational Laurent polynomials, with two tangent
directions when needed. A failed multiplication propagates through the result. -/

public section
namespace QS.TStar.Grading
open Cert Cert.Place

structure TableOps (E : Type*) where
  rat : ℚ → E
  add : E → E → E
  mul : E → E → E

namespace TableOps

variable {E A : Type*} [CommRing A] [Algebra ℚ A]

structure Represents (o : TableOps E) (A : Type*) [CommRing A] [Algebra ℚ A] where
  rel : E → A → Prop
  rat : ∀ q, rel (o.rat q) (algebraMap ℚ A q)
  add : ∀ {e f x y}, rel e x → rel f y → rel (o.add e f) (x+y)
  mul : ∀ {e f x y}, rel e x → rel f y → rel (o.mul e f) (x*y)

@[expose] def jet (o : TableOps E) : TableOps (E × E) where
  rat q := (o.rat q, o.rat 0)
  add p q := (o.add p.1 q.1, o.add p.2 q.2)
  mul p q := (o.mul p.1 q.1, o.add (o.mul p.1 q.2) (o.mul p.2 q.1))

def Represents.jet {o : TableOps E} (t : o.Represents A) : o.jet.Represents (DualNumber A) where
  rel p a := t.rel p.1 a.fst ∧ t.rel p.2 a.snd
  rat q := ⟨t.rat q, by change t.rel (o.rat 0) 0; simpa only [map_zero] using t.rat 0⟩
  add hp hq := ⟨t.add hp.1 hq.1,t.add hp.2 hq.2⟩
  mul hp hq := ⟨t.mul hp.1 hq.1, by
    convert t.add (t.mul hp.1 hq.2) (t.mul hp.2 hq.1) using 1 <;> first | rfl | apply congrArg _; exact mul_comm ..⟩

@[expose] def product (o : TableOps E) (l : List E) : E := l.foldr o.mul (o.rat 1)
@[expose] def sum (o : TableOps E) (l : List E) : E := l.foldr o.add (o.rat 0)

theorem Represents.product {o : TableOps E} (t : o.Represents A) {ι : Type*}
    (l : List ι) (f : ι → E) (v : ι → A) (h : ∀ i ∈ l, t.rel (f i) (v i)) :
    t.rel (o.product (l.map f)) (l.map v).prod := by
  induction l with
  | nil => simpa [TableOps.product] using t.rat 1
  | cons a l ih => exact t.mul (h _ (List.mem_cons_self ..)) (ih (fun i hi => h i (List.mem_cons_of_mem _ hi)))

theorem Represents.sum {o : TableOps E} (t : o.Represents A) {ι : Type*}
    (l : List ι) (f : ι → E) (v : ι → A) (h : ∀ i ∈ l, t.rel (f i) (v i)) :
    t.rel (o.sum (l.map f)) (l.map v).sum := by
  induction l with
  | nil => simpa [TableOps.sum] using t.rat 0
  | cons a l ih => exact t.add (h _ (List.mem_cons_self ..)) (ih (fun i hi => h i (List.mem_cons_of_mem _ hi)))

@[expose] def velocityTable (o : TableOps E) (f : Fin 24 → E) (n : ℕ) (T : TermTable) : E :=
  o.mul (o.rat T.scale) (o.sum ((T.wordsOfWeight velocityWeight n).map fun t =>
    o.mul (o.rat (t.1 : ℚ)) (o.product ((factors t.2).map f))))

theorem Represents.velocityTable {o : TableOps E} (t : o.Represents A) {f : Fin 24 → E} {v : Fin 24 → A}
    (h : ∀ j, t.rel (f j) (v j)) (n : ℕ) (T : TermTable) :
    t.rel (o.velocityTable f n T) (velocityTableValue v n T) := by
  apply t.mul (t.rat _)
  apply t.sum
  intro s _
  apply t.mul (by simpa only [map_intCast] using t.rat (s.1 : ℚ))
  exact t.product _ _ _ fun j _ => h j

@[expose] def velocitySlope (o : TableOps E) (f : Fin 24 → E) (i : Fin 24) : E :=
  if h : i.val < 7 then o.velocityTable f (velocityWeight i+1) (fieldTable (fieldCoord ⟨i,h⟩))
  else if h' : i.val < 10 then o.mul (o.mul (o.rat (-1)) (o.mul (f i) (f i)))
    (o.velocityTable f 1 (fieldTable (position ⟨i.val-7, by omega⟩)))
  else o.rat 0

@[expose] def velocityJet (o : TableOps E) (f : Fin 24 → E) (i : Fin 24) : E × E :=
  (f i, o.velocitySlope f i)

theorem Represents.velocityJet {o : TableOps E} (t : o.Represents A) {f : Fin 24 → E} {v : Fin 24 → A}
    (h : ∀ j, t.rel (f j) (v j)) (i : Fin 24) : t.jet.rel (o.velocityJet f i) (Grading.velocityJet v i) := by
  refine ⟨h i, ?_⟩
  change t.rel (o.velocitySlope f i) (Grading.velocitySlope v i)
  unfold TableOps.velocitySlope Grading.velocitySlope
  split_ifs with hi hi'
  · exact t.velocityTable h _ _
  · simpa only [map_neg, map_one, neg_one_mul, ← sq] using
      t.mul (t.mul (t.rat (-1)) (t.mul (h i) (h i))) (t.velocityTable h 1 (fieldTable (position ⟨i.val-7, by omega⟩)))
  · simpa only [map_zero] using t.rat 0

@[expose] def seed (o : TableOps E) (f : Fin 24 → E) (b : Fin 3) : E :=
  o.velocityTable f (nineDegree b) (rowTable b.castSucc)

@[expose] def first (o : TableOps E) (f : Fin 24 → E) (b : Fin 3) : E :=
  o.add (o.jet.seed (o.velocityJet f) b).2 (o.mul (o.mul (o.rat (nineCharge b)) (f 3)) (o.seed f b))

@[expose] def second (o : TableOps E) (f : Fin 24 → E) (b : Fin 3) : E :=
  o.add (o.jet.first (o.velocityJet f) b).2 (o.mul (o.mul (o.rat (nineCharge b)) (f 3)) (o.first f b))

theorem Represents.seed {o : TableOps E} (t : o.Represents A) {f : Fin 24 → E} {v : Fin 24 → A}
    (h : ∀ j, t.rel (f j) (v j)) (b : Fin 3) : t.rel (o.seed f b) (velSeed v b) := t.velocityTable h _ _

theorem Represents.first {o : TableOps E} (t : o.Represents A) {f : Fin 24 → E} {v : Fin 24 → A}
    (h : ∀ j, t.rel (f j) (v j)) (b : Fin 3) : t.rel (o.first f b) (velFirst v b) := by
  exact t.add (t.jet.seed (t.velocityJet h) b).2
    (t.mul (t.mul (by simpa only [map_intCast] using t.rat (nineCharge b : ℚ)) (h 3)) (t.seed h b))

theorem Represents.second {o : TableOps E} (t : o.Represents A) {f : Fin 24 → E} {v : Fin 24 → A}
    (h : ∀ j, t.rel (f j) (v j)) (b : Fin 3) : t.rel (o.second f b) (velSecond v b) := by
  exact t.add (t.jet.first (t.velocityJet h) b).2
    (t.mul (t.mul (by simpa only [map_intCast] using t.rat (nineCharge b : ℚ)) (h 3)) (t.first h b))

@[expose] def nine (o : TableOps E) (f : Fin 24 → E) (i : Fin 9) : E :=
  ![o.seed f (nineSeed i), o.first f (nineSeed i), o.second f (nineSeed i)] ⟨i.val%3, by omega⟩

theorem Represents.nine {o : TableOps E} (t : o.Represents A) {f : Fin 24 → E} {v : Fin 24 → A}
    (h : ∀ j, t.rel (f j) (v j)) (i : Fin 9) : t.rel (o.nine f i) (velNine v i) := by
  fin_cases i
  · exact t.seed h 0
  · exact t.first h 0
  · exact t.second h 0
  · exact t.seed h 1
  · exact t.first h 1
  · exact t.second h 1
  · exact t.seed h 2
  · exact t.first h 2
  · exact t.second h 2

end TableOps
end QS.TStar.Grading
