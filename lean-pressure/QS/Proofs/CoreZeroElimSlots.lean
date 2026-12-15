module

public import QS.Proofs.CoreZeroElimFrame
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

/-! Cartesian contractions of ordered derivatives. The coefficients of the slots are frozen at the evaluation point. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

abbrev Slot := Fin 3 → C
abbrev Word := List Slot

def basis (X : VF) : Slot := fun i => liftR fun x => X x i
def bySlot (a : Slot) (g : Fin 3 → F) : F :=
  fixed (a 0)*g 0 + fixed (a 1)*g 1 + fixed (a 2)*g 2

def fr : Word → F → F
  | [], f => f
  | a::l, f => bySlot a fun i => fr l (act (unit i) f)

def op (a : Slot) (f : F) := bySlot a fun i => act (unit i) f
def coef (a : Slot) (g : C) : C := op a (fixed g) 0
def changeSlot (a c : Slot) : Slot := fun i => coef a (c i)
def mult (k : C) (a : Slot) : Slot := fun i => k*a i

def yo (b : Background) : Slot := mult (-ii) (basis (L b))
def zo (b : Background) : Slot := mult (fun _ => (2:ℂ)⁻¹) (basis (N b)+yo b)

variable {b : Background} {f g : F} {X : VF} {a c : Slot} {l r : Word} {n m : ℕ}

def SlotSm (b : Background) (a : Slot) := ∀ i, Sm b (a i)
def Live (b : Background) (l : Word) := ∀ a ∈ l, SlotSm b a

theorem SlotSm.basis (s : Sm b X) : SlotSm b (basis X) := fun i => (s.coord i).complex
theorem SlotSm.add (s : SlotSm b a) (p : SlotSm b c) : SlotSm b (a+c) := fun i => (s i).add (p i)
theorem SlotSm.mult {k : C} (s : SlotSm b a) (p : Sm b k) : SlotSm b (mult k a) :=
  fun i => p.mul (s i)

theorem Live.head (s : Live b (a::l)) : SlotSm b a := s a (List.mem_cons_self ..)
theorem Live.tail (s : Live b (a::l)) : Live b l :=
  fun _ h => s _ (List.mem_cons_of_mem _ h)
theorem Live.cons (s : Live b l) (p : SlotSm b a) : Live b (a::l) := by
  intro c hc
  rcases List.mem_cons.mp hc with rfl|h
  · exact p
  exact s _ h

theorem op_basis (X : VF) (f : F) : op (basis X) f = act X f := by
  funext z x
  change _ = fderiv ℝ (f z) x (X x)
  conv_rhs => rw [E3.eq_sum_single (X x),map_add,map_add,map_smul,map_smul,map_smul]
  simp only [Complex.real_smul]
  rfl

theorem op_add (a c : Slot) (f : F) : op (a+c) f = op a f + op c f := by
  unfold op bySlot
  simp only [Pi.add_apply,show ∀ x y : C, fixed (x+y) = fixed x + fixed y from fun _ _ => rfl]
  ring

theorem op_mult (k : C) (a : Slot) (f : F) : op (mult k a) f = fixed k * op a f := by
  simp only [op,bySlot,mult,show ∀ x y : C, fixed (x*y) = fixed x * fixed y from fun _ _ => rfl]
  ring

theorem op_y (b : Background) (f : F) : op (yo b) f = fixed (-ii) * act (L b) f := by
  rw [yo,op_mult,op_basis]

theorem op_z (b : Background) (f : F) :
    op (zo b) f = fixed (fun _ => (2:ℂ)⁻¹)*(act (N b) f+op (yo b) f) := by
  rw [zo,op_mult,op_add,op_basis]

theorem Smooth.op (s : Smooth b f) (p : SlotSm b a) : Smooth b (op a f) := by
  have h (i) := (s.dir (Sm.unit i)).mul (p i)
  exact ((h 0).add (h 1)).add (h 2)

theorem Smooth.fr (s : Smooth b f) (p : Live b l) : Smooth b (fr l f) := by
  induction l generalizing f with
  | nil => exact s
  | cons a l ih =>
    have h (i) := (ih (s.dir (Sm.unit i)) p.tail).mul (p.head i)
    exact ((h 0).add (h 1)).add (h 2)

theorem Order.fr (s : Row b n f) (p : Live b l) : Row b (n+l.length) (fr l f) := by
  induction l generalizing f n with
  | nil => exact s
  | cons a l ih =>
    have h (i) := (ih (s.pd (input b) i) p.tail).mul (p.head i)
    rw [List.length_cons,← Nat.add_assoc,Nat.add_right_comm]
    exact ((h 0).add (h 1)).add (h 2)

theorem Same.fr (s : Same b f g) (l : Word) : Same b (fr l f) (fr l g) := by
  induction l generalizing f g with
  | nil => exact s
  | cons a l ih =>
    filter_upwards [ih (s.dir (unit 0)),ih (s.dir (unit 1)),ih (s.dir (unit 2))] with x h i j z
    simp only [fr,bySlot,Pi.add_apply,Pi.mul_apply,h z,i z,j z]

theorem Same.op (s : Same b f g) (a : Slot) : Same b (op a f) (op a g) := s.fr [a]

theorem fr_sub (s : Smooth b f) (t : Smooth b g) (l : Word) :
    Same b (fr l (f-g)) (fr l f-fr l g) := by
  induction l generalizing f g with
  | nil => exact Eventually.of_forall fun _ _ => rfl
  | cons a l ih =>
    have k (i) : Same b (fr l (act (unit i) (f-g)))
        (fr l (act (unit i) f) - fr l (act (unit i) g)) := by
      filter_upwards [(act_sub s t (unit i)).fr l,ih (s.dir (Sm.unit i)) (t.dir (Sm.unit i))]
        with x h k z using (h z).trans (k z)
    filter_upwards [k 0,k 1,k 2] with x h i j z
    simp only [fr,bySlot,Pi.add_apply,Pi.mul_apply,h z,i z,j z,Pi.sub_apply]
    ring

end
end QS.CoreZero.Elim
