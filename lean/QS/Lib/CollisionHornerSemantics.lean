module

public import QS.Lib.CollisionHornerForm
public import QS.Lib.CollisionSymbolicRepresentation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! A certified intermediate row can be substituted before the next charged derivative.
Its identity holds also in dual rings, where the three inverse pairs are preserved. -/

@[expose] public section
namespace QS.TStar.Grading.CollisionHorner
open RowProgram
open Cert Cert.Place

def Admissible {A : Type*} [CommRing A] (x : Fin 24 → A) : Prop :=
  x 10 = 1 ∧ ∀ j : Fin 3, x ⟨j.val,by omega⟩ * x ⟨j.val+7,by omega⟩ = 1

private theorem dual_inverse {A : Type*} [CommRing A] (p q v : A) (hp : p*q=1) :
    tangentPair p v * tangentPair q ((-1*(q*q))*v) = (1 : DualNumber A) := by
  apply TrivSqZeroExt.ext
  · exact hp
  · change p*((-1*(q*q))*v) + v*q = 0
    linear_combination -(q*v)*hp

theorem admissible_direction {A : Type*} [CommRing A] [Algebra ℚ A] {x : Fin 24 → A} (hx : Admissible x)
    (z h : A) : Admissible (fun j => tangentPair (x j) (ringSlope x z h j)) := by
  constructor
  · change tangentPair (x 10) 0 = 1
    rw [hx.1]; rfl
  · intro j
    fin_cases j
    · exact dual_inverse _ _ _ (hx.2 0)
    · exact dual_inverse _ _ _ (hx.2 1)
    · exact dual_inverse _ _ _ (hx.2 2)

def Models (p : RowProgram) (f : Form) : Prop :=
  ∀ {A : Type} [CommRing A] [Algebra ℚ A] (x : Fin 24 → A) (z h : A), Admissible x → h^2=0 →
    f.value (letters x z h) = p.ringEval x z h

inductive Cached where
  | direct (p : RowProgram)
  | useForm (p : RowProgram) (f : Form)

namespace Cached

def program : Cached → RowProgram
  | .direct p | .useForm p _ => p

def Valid : Cached → Prop
  | .direct _ => True
  | .useForm p f => Models p f

def calculate {E : Type} (o : TableOps E) (x : Fin 24 → E) (z h : E) : Cached → E
  | .direct p => p.trimEvaluate o x z h
  | .useForm _ f => f.run o (letters x z h)

theorem calculate_rep (p : Cached) (hp : p.Valid) {A E : Type} [CommRing A] [Algebra ℚ A]
    {o : TableOps E} (r : o.Represents A) {v : Fin 24 → E} {x : Fin 24 → A} (henv : Admissible x)
    (hx : ∀ i,r.rel (v i) (x i)) {Z H : E} {z h : A} (hz : r.rel Z z) (hh : r.rel H h) (h0 : h^2=0) :
    r.rel (p.calculate o v Z H) (p.program.ringEval x z h) := by
  cases p with
  | direct p => exact trimEvaluate_rep p r hx hz hh h0
  | useForm p f =>
    change r.rel (f.run o _) (p.ringEval x z h)
    rw [← hp x z h henv h0]
    apply f.run_rep r
    intro j
    unfold letters
    split <;> first | exact hx _ | split <;> assumption

end Cached

end QS.TStar.Grading.CollisionHorner
