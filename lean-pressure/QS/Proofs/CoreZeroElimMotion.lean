module

public import QS.Proofs.CoreZeroElimSlots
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

/-! Moving a frozen test differentiates exactly one slot at a time. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {l : Word} {u v : F} {a c : Slot} {g : C}

theorem Same.trans (s : Same b u v) {w : F} (t : Same b v w) : Same b u w :=
  (s.and t).mono fun _ h z => (h.1 z).trans (h.2 z)

theorem Same.add {p q : F} (s : Same b u v) (t : Same b p q) : Same b (u+p) (v+q) :=
  (s.and t).mono fun _ h z => congrArg₂ (· + ·) (h.1 z) (h.2 z)

theorem Same.sub {p q : F} (s : Same b u v) (t : Same b p q) : Same b (u-p) (v-q) :=
  (s.and t).mono fun _ h z => congrArg₂ (· - ·) (h.1 z) (h.2 z)

theorem Same.mul (s : Same b u v) (h : C) : Same b (fixed h*u) (fixed h*v) :=
  s.mono fun _ hx z => congrArg (h _ * ·) (hx z)

theorem Same.refl (u : F) : Same b u u := Eventually.of_forall fun _ _ => rfl

theorem Same.eq (s : Same b u v) {w : F} (h : v = w) : Same b u w := h ▸ s

theorem op_mul (s : Sm b g) (t : Smooth b u) (a : Slot) :
    Same b (op a (fixed g * u)) (fixed g * op a u + fixed (coef a g) * u) := by
  have k (i) := act_mul s t (unit i)
  filter_upwards [k 0,k 1,k 2] with x q w e z
  simp only [op,bySlot,Pi.mul_apply,Pi.add_apply,q z,w z,e z,coef]
  simp only [fixed,act,Pi.add_apply,Pi.mul_apply]
  ring

theorem op_plus (s : Smooth b u) (t : Smooth b v) (a : Slot) :
    Same b (op a (u+v)) (op a u + op a v) := by
  have k := fr_sub (s.add t) t [a]
  rw [add_sub_cancel_right] at k
  exact k.mono fun _ h z => (sub_eq_iff_eq_add.mp (h z).symm)

theorem op_bySlot {p : Fin 3 → F} (s : SlotSm b c) (t : ∀ i, Smooth b (p i)) (a : Slot) :
    Same b (op a (bySlot c p))
      (bySlot c (fun i => op a (p i)) + bySlot (changeSlot a c) p) := by
  have k (i) := (t i).mul (s i)
  have m (i) := op_mul (s i) (t i) a
  apply ((op_plus ((k 0).add (k 1)) (k 2) a).trans
    (((op_plus (k 0) (k 1) a).trans ((m 0).add (m 1))).add (m 2))).eq
  unfold bySlot changeSlot
  ring

def swaps (a : Slot) : Word → List Word
  | [] => []
  | c::l => (changeSlot a c :: l) :: (swaps a l).map (List.cons c)

def total (r : List Word) (u : F) := (r.map fun l => fr l u).sum

theorem total_cons (a : Slot) (r : List Word) (u : F) :
    total (r.map (List.cons a)) u = bySlot a (fun i => total r (act (unit i) u)) := by
  induction r with
  | nil => simp [total,bySlot]
  | cons l r ih =>
    rw [List.map_cons,show total ((a::l)::r.map (List.cons a)) u =
      fr (a::l) u + total (r.map (List.cons a)) u from rfl,ih,fr]
    simp only [bySlot,total,List.map_cons,List.sum_cons]
    ring

theorem op_fr (s : Smooth b u) (p : Live b l) (a : Slot) :
    Same b (op a (fr l u)) (fr (l ++ [a]) u + total (swaps a l) u) := by
  induction l generalizing u with
  | nil =>
    rw [swaps,show total [] u = 0 from rfl,add_zero]
    exact Same.refl _
  | cons c l ih =>
    have k (i) := (s.dir (Sm.unit i)).fr p.tail
    have e (i) := ih (s.dir (Sm.unit i)) p.tail
    rw [fr,swaps,List.cons_append,fr,
      show total ((changeSlot a c::l)::(swaps a l).map (List.cons c)) u =
        fr (changeSlot a c::l) u + total ((swaps a l).map (List.cons c)) u from rfl,
      total_cons,fr]
    apply (op_bySlot p.head k a).trans
    filter_upwards [e 0,e 1,e 2] with x q w g z
    simp only [bySlot,Pi.add_apply,Pi.mul_apply,q z,w z,g z]
    ring

end
end QS.CoreZero.Elim
