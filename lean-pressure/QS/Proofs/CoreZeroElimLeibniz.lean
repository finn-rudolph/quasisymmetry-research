module

public import QS.Proofs.CoreZeroElimSymmetry
public import QS.Proofs.CoreZeroElimDivide
import QS.Lib.FrenetCross
import QS.Lib.Vector3
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.FDeriv.CompCLM
import Mathlib.Tactic.Module
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Prolong multiplication and a single variable direction exactly, including every coefficient derivative. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {l : Word} {f : C} {u : F} {a : Slot}

theorem act_fixed (X : VF) (f : C) : act X (fixed f) = fixed (D X f) := rfl

theorem fr_mul (s : Sm b f) (t : Smooth b u) (l : Word) :
    Same b (fr l (fixed f*u)) (divide l (fun p q => fr p (fixed f) * fr q u)) := by
  induction l generalizing f u with
  | nil => exact Same.refl _
  | cons a l ih =>
    let left (i : Fin 3) : Kernel :=
      fun p q => fr p (fixed (D (unit i) f)) * fr q u
    let right (i : Fin 3) : Kernel :=
      fun p q => fr p (fixed f) * fr q (act (unit i) u)
    have k (i : Fin 3) : Same b (fr l (act (unit i) (fixed f * u)))
        (divide l (right i) + divide l (left i)) :=
      ((act_mul s t (unit i)).fr l).trans
        ((fr_plus ((t.dir (Sm.unit i)).mul s) (t.mul (s.dir (Sm.unit i))) l).trans
          ((ih s (t.dir (Sm.unit i))).add (ih (s.dir (Sm.unit i)) t)))
    rw [fr,divide]
    apply ((((k 0).mul (a 0)).add ((k 1).mul (a 1))).add ((k 2).mul (a 2))).eq
    rw [divide_add]
    have m (p q : Word) :
        fr (a::p) (fixed f) * fr q u = bySlot a (fun i => left i p q) := by
      simp only [fr,act_fixed,left,bySlot]
      ring
    have n (p q : Word) :
        fr p (fixed f) * fr (a::q) u = bySlot a (fun i => right i p q) := by
      simp only [fr,right,bySlot]
      ring
    simp only [m,n,divide_bySlot]
    unfold bySlot
    ring

def takeSlot (p : Word) (a : Slot) : Slot :=
  fun i => fr p (fixed (a i)) 0

theorem fr_fixed (p : Word) (f : C) : fr p (fixed f) = fixed (fr p (fixed f) 0) := by
  induction p generalizing f with
  | nil => rfl
  | cons a p ih =>
    funext z x
    have h (i) : fr p (act (unit i) (fixed f)) z x =
        fr p (act (unit i) (fixed f)) 0 x :=
      congrFun (congrFun (ih (D (unit i) f)) z) x
    simp only [fr,bySlot,Pi.mul_apply,Pi.add_apply,h,fixed]

theorem fr_op (s : SlotSm b a) (t : Smooth b u) (l : Word) :
    Same b (fr l (op a u))
      (divide l fun p q => fr (takeSlot p a :: q) u) := by
  have k (i) := fr_mul (s i) (t.dir (Sm.unit i)) l
  have h (i) := (t.dir (Sm.unit i)).mul (s i)
  apply ((fr_plus ((h 0).add (h 1)) (h 2) l).trans
    (((fr_plus (h 0) (h 1) l).trans ((k 0).add (k 1))).add (k 2))).eq
  rw [← divide_add,← divide_add]
  apply divide_eq
  intro p q _
  simp only [fr,bySlot,takeSlot]
  rw [fr_fixed p (a 0),fr_fixed p (a 1),fr_fixed p (a 2)]
  rfl

end
end QS.CoreZero.Elim
