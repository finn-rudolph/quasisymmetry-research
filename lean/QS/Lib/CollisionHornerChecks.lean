module

public import QS.Lib.CollisionHornerSemantics
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

@[expose] public section
namespace QS.TStar.Grading.CollisionHorner
open Cert Cert.Place

/-- The coefficient alphabet puts the inverse pairs in the same slots as the chart arithmetic. -/
def genericIndex (j : Fin 24) : ℕ :=
  if j.val < 3 then j.val+1 else if j.val < 7 then j.val+4 else if j.val < 10 then j.val-3 else j.val

def genericValues {A : Type*} [CommRing A] (x : Fin 24 → A) (z : A) (j : ℕ) : A :=
  if j=0 then z else if e : j < 4 then x ⟨j-1,by omega⟩ else if e : j < 7 then x ⟨j+3,by omega⟩
  else if e : j < 11 then x ⟨j-4,by omega⟩ else if f : j < 24 then x ⟨j,f⟩ else 0

abbrev CoeffPair := Sym × Sym

noncomputable def constPair (e : Sym) : CoeffPair := (e,quickOps.rat 0)
noncomputable def genericX (j : Fin 24) : CoeffPair :=
  constPair (if j.val=10 then quickOps.rat 1 else some (varPoly (genericIndex j)))
noncomputable def genericZ : CoeffPair := constPair (some (varPoly 0))
noncomputable def genericH : CoeffPair := (quickOps.rat 0,quickOps.rat 1)

noncomputable def pairTest (a b : CoeffPair) : Bool := samePoly a.1 b.1 && samePoly a.2 b.2

noncomputable def sourceTest (p : Cached) (f : Form) : Bool :=
  pairTest (p.calculate quickOps.jet genericX genericZ genericH)
    (f.run quickOps.jet (letters genericX genericZ genericH))

def linearRep {E A : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    (h : A) (hh : h^2=0) : o.jet.Represents A where
  rel e v := ∃ a b, r.rel e.1 a ∧ r.rel e.2 b ∧ v=a+h*b
  rat q := ⟨_,0,r.rat q,by change r.rel (o.rat 0) 0; simpa only [map_zero] using r.rat 0,by ring⟩
  add {p q v w} h₁ h₂ := by
    obtain ⟨a,b,ha,hb,rfl⟩ := h₁
    obtain ⟨c,d,hc,hd,rfl⟩ := h₂
    exact ⟨_,_,r.add ha hc,r.add hb hd,by ring⟩
  mul {p q v w} h₁ h₂ := by
    obtain ⟨a,b,ha,hb,rfl⟩ := h₁
    obtain ⟨c,d,hc,hd,rfl⟩ := h₂
    exact ⟨_,_,r.mul ha hc,r.add (r.mul ha hd) (r.mul hb hc),by linear_combination b*d*hh⟩

theorem generic_units {A : Type} [CommRing A] (x : Fin 24 → A) (z : A) (h : Admissible x) :
    ∀ ij ∈ collisionPairs,genericValues x z ij.1*genericValues x z ij.2=1 := by
  intro ij hij
  simp only [collisionPairs,List.mem_cons,List.not_mem_nil,or_false] at hij
  rcases hij with rfl|rfl|rfl
  · exact h.2 0
  · exact h.2 1
  · exact h.2 2

noncomputable def genericRep {A : Type} [CommRing A] [Algebra ℚ A] (x : Fin 24 → A) (z h : A)
    (he : Admissible x) (h0 : h^2=0) : quickOps.jet.Represents A :=
  linearRep (quickRep (genericValues x z) (generic_units x z he)) h h0

theorem generic_inputs {A : Type} [CommRing A] [Algebra ℚ A] (x : Fin 24 → A) (z h : A)
    (he : Admissible x) (h0 : h^2=0) :
    let R := genericRep x z h he h0
    (∀ j,R.rel (genericX j) (x j)) ∧ R.rel genericZ z ∧ R.rel genericH h := by
  let y := genericValues x z
  let r := quickRep y (generic_units x z he)
  let R := genericRep x z h he h0
  have hr0 : r.rel (quickOps.rat 0) 0 := by simpa only [map_zero] using r.rat 0
  have hr1 : r.rel (quickOps.rat 1) 1 := by simpa only [map_one] using r.rat 1
  have central {e : Sym} {v : A} (h' : r.rel e v) : R.rel (constPair e) v :=
    ⟨v,0,h',hr0,by ring⟩
  refine ⟨?_,central (quickRep_var y 0),⟨0,1,hr0,hr1,by ring⟩⟩
  intro j
  by_cases hj : j.val=10
  · have hj' : j=10 := Fin.ext hj
    subst j; rw [he.1]; exact central hr1
  · simp only [genericX,if_neg hj]
    apply central
    have hy : y (genericIndex j) = x j := by fin_cases j <;> first | rfl | contradiction
    rw [← hy]; exact quickRep_var y _

theorem generic_letters {A : Type} [CommRing A] [Algebra ℚ A] (x : Fin 24 → A) (z h : A)
    (he : Admissible x) (h0 : h^2=0) (j : Fin 26) :
    (genericRep x z h he h0).rel (letters genericX genericZ genericH j) (letters x z h j) := by
  obtain ⟨hX,hZ,hH⟩ := generic_inputs x z h he h0
  unfold letters; split <;> first | exact hX _ | split <;> assumption

theorem pairTest_sound {A : Type} [CommRing A] [Algebra ℚ A] (x : Fin 24 → A) (z h : A)
    (he : Admissible x) (h0 : h^2=0) {p q : CoeffPair} {v w : A}
    (hp : (genericRep x z h he h0).rel p v) (hq : (genericRep x z h he h0).rel q w)
    (H : pairTest p q = true) : v=w := by
  obtain ⟨a,b,ha,hb,ev⟩ := hp
  obtain ⟨c,d,hc,hd,ew⟩ := hq
  obtain ⟨hA,hB⟩ := Bool.and_eq_true_iff.mp H
  rw [ev,ew,samePoly_sound _ ha hc hA,samePoly_sound _ hb hd hB]

theorem models_of_sourceTest {p : Cached} (hp : p.Valid) {f : Form} (hc : sourceTest p f = true) :
    Models p.program f := by
  intro A _ _ x z h henv h0
  let R := genericRep x z h henv h0
  obtain ⟨hX,hZ,hH⟩ := generic_inputs x z h henv h0
  exact (pairTest_sound x z h henv h0 (p.calculate_rep hp R henv hX hZ hH h0)
    (f.run_rep R (generic_letters x z h henv h0)) hc).symm

noncomputable def chartForm (f : Form) (i : Fin 24) (im : Bool) : Sym :=
  let o := quickOps
  let v := f.run symbolicOps (letters symbolicRawLetters (symbolicScalar (some (varPoly 0)))
    ((o.rat 0,o.rat 1),(o.rat 0,o.rat 0)))
  let nt : List Sym := if unitExponent i < 0 then List.replicate (unitExponent i).natAbs (some (varPoly 1))
    else List.replicate (unitExponent i).natAbs (some (varPoly 4))
  o.mul (o.product ((some (varPoly 5)) :: some (varPoly 6) :: nt)) (if im then v.2.2 else v.1.2)

noncomputable def chartTest (f : Form) (i : Fin 24) (im : Bool) : Bool :=
  samePoly (chartForm f i im) (symbolExpectation i im)

end QS.TStar.Grading.CollisionHorner
