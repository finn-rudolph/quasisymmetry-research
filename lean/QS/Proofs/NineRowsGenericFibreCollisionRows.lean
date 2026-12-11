module

public import QS.Proofs.NineRowsGenericFibreFamilyEquations
public import QS.Proofs.NineRowsGenericFibreNormMinor
public import QS.Lib.NineRowsGenericFibrePivotTrace
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Evaluate the verified C1 rows in the quadratic division algorithm.
Its three quotient coefficients express the exact difference between
the actual row and the candidate linear remainder, over any base ring. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar TStar.Grading
noncomputable section

def familyRecipe {D : Type} (o : TableOps D) (i : Fin 9) (x : ℕ → D) (z h : D) :=
  o.sum ((storedRow i).map fun t =>
    o.mul (o.mul (packedValue o x 21 [t]) (tablePower o z (stateTarget i-packedState t.2)))
      (tablePower o h (velocityTarget i-packedVelocity t.2)))

theorem familyRecipe_read {A D : Type} [CommRing A] [Algebra ℚ A] {o : TableOps D} (r : o.Represents A) (i : Fin 9)
    (X : ℕ → D) (Z H : D) (x : ℕ → A) (z h : A) (hx : ∀ j, r.rel (X j) (x j)) (hz : r.rel Z z) (hh : r.rel H h) :
    r.rel (familyRecipe o i X Z H) (familyRow i x z h) := by
  apply r.sum
  intro t ht
  have he (v : ℤ × ℕ) (hv : v ∈ [t]) : v.2<256^21 := by
    have hh' : v=t := by simpa using hv
    exact hh' ▸ (packed_bounds i t ht).1
  have hm := packedValue_rep r hx 21 [t] he
  rw [eval_cons,eval_nil,add_zero] at hm
  exact r.mul (r.mul hm (tablePower_rep r hz _)) (tablePower_rep r hh _)

variable {A : Type} [CommRing A] [Algebra ℚ A]

structure QuadPivot (A : Type) where
  v0 : A
  v1 : A
  e0 : A
  e1 : A
  s0 : A
  s1 : A

def QuadPivot.map {B : Type} [CommRing B] (f : A →+* B) (p : QuadPivot A) : QuadPivot B :=
  ⟨f p.v0,f p.v1,f p.e0,f p.e1,f p.s0,f p.s1⟩

def finitePivot (c : CollisionCase) (X : ℕ → A) : QuadPivot A :=
  ⟨(c.pivot 0).qeval X,(c.pivot 1).qeval X,(c.pivot 2).qeval X,(c.pivot 3).qeval X,(c.pivot 4).qeval X,(c.pivot 5).qeval X⟩

def traceSlots (p : QuadPivot A) (y : ℕ → A) (j : ℕ) : PivotTrace A :=
  match j with
  | 4 => .coord (y 4)
  | 5 => .vCoord (y 5) p.v0 p.v1
  | 6 => .eCoord (y 6) p.e0 p.e1
  | n => .constant (y n)

def traceRow (p : QuadPivot A) (y : ℕ → A) (z h : A) (i : Fin 9) : PivotTrace A :=
  familyRecipe (PivotTrace.ops (y 4) p.s0 p.s1) i (traceSlots p y) (.constant z) (.constant h)

theorem row_trace_read (p : QuadPivot A) (y : ℕ → A) (z h : A) (i : Fin 9) :
    (traceRow p y z h i).value=familyRow i y z h ∧
    PivotTrace.valid (y 4) p.s0 p.s1 (y 5-(p.v0+p.v1*y 4)) (y 6-(p.e0+p.e1*y 4)) (traceRow p y z h i) := by
  let t := PivotTrace.reads (y 4) p.s0 p.s1 (y 5-(p.v0+p.v1*y 4)) (y 6-(p.e0+p.e1*y 4))
  have hv : ∀ j, t.rel (traceSlots p y j) (y j) := by
    intro j
    unfold traceSlots
    split
    · exact ⟨rfl,PivotTrace.valid_coord ..⟩
    · exact ⟨rfl,PivotTrace.valid_v ..⟩
    · exact ⟨rfl,PivotTrace.valid_e ..⟩
    · exact ⟨rfl,PivotTrace.valid_const ..⟩
  exact familyRecipe_read t i (traceSlots p y) (.constant z) (.constant h) y z h hv
    ⟨rfl,PivotTrace.valid_const ..⟩ ⟨rfl,PivotTrace.valid_const ..⟩

def pivotRowId : Fin 3 → Fin 9 := ![0,3,6]
def dividingRowId : Fin 4 → Fin 9 := ![1,2,4,7]

theorem pivotRow_transfer (p : QuadPivot A) (y : ℕ → A) (z h : A) (I : Ideal A)
    (hrows : ∀ i, familyRow i y z h=0)
    (hr : ∀ j, (traceRow p y z h (pivotRowId j)).remainder (y 4) ∈ I)
    (hJ : IsUnit (PivotTrace.jacobian (fun j => traceRow p y z h (pivotRowId j))).det) :
    y 4*y 4-p.s0-p.s1*y 4 ∈ I ∧ ∀ i, (traceRow p y z h i).remainder (y 4) ∈ I := by
  have hv (i : Fin 9) := (row_trace_read p y z h i).2
  have hz (i : Fin 9) := ((row_trace_read p y z h i).1).trans (hrows i)
  have h := PivotTrace.pivot_errors I _ _ _ _ _ _ (fun j => hv (pivotRowId j)) (fun j => hz (pivotRowId j)) hr hJ
  exact ⟨h.2.2,fun i => PivotTrace.row_remainder I _ (hv i) (hz i) h⟩

end
end QS.NineRowsGenericFibreProof
