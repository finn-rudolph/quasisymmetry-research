module

public import QS.Proofs.CoreZeroElimSlots
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The Leibniz sum partitions labelled slots. Equal letters still count as distinct slots. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

abbrev Kernel := Word → Word → F

def divide : Word → Kernel → F
  | [], k => k [] []
  | a::l, k => divide l (fun p q => k (a::p) q + k p (a::q))

variable {b : Background} {l : Word} {P : F → Prop} {u v : Kernel}

theorem divide_add (l : Word) (u v : Kernel) :
    divide l (fun p q => u p q + v p q) = divide l u + divide l v := by
  induction l generalizing u v with
  | nil => rfl
  | cons a l ih =>
    rw [divide,divide,divide,← ih]
    exact congrArg (divide l) (by funext p q; exact add_add_add_comm ..)

theorem divide_scale (l : Word) (u : Kernel) (k : F) :
    divide l (fun p q => k * u p q) = k * divide l u := by
  induction l generalizing u with
  | nil => rfl
  | cons a l ih =>
    rw [divide,divide,← ih]
    simp only [mul_add]

theorem divide_bySlot (l : Word) (a : Slot) (g : Fin 3 → Kernel) :
    divide l (fun p q => bySlot a (fun i => g i p q)) =
      bySlot a (fun i => divide l (g i)) := by
  unfold bySlot
  rw [divide_add,divide_add,divide_scale,divide_scale,divide_scale]

def Split (l p q : Word) := p.Sublist l ∧ q.Sublist l ∧ p.length+q.length = l.length

theorem Split.left {p q} (h : Split l p q) (a : Slot) : Split (a::l) (a::p) q := by
  rcases h with ⟨s,t,e⟩
  exact ⟨s.cons_cons _,t.cons _,by simp only [List.length_cons]; omega⟩

theorem Split.right {p q} (h : Split l p q) (a : Slot) : Split (a::l) p (a::q) :=
  ⟨h.1.cons _,h.2.1.cons_cons _,by simp [← Nat.add_assoc,h.2.2]⟩

theorem divide_eq (e : ∀ p q, Split l p q → u p q = v p q) : divide l u = divide l v := by
  induction l generalizing u v with
  | nil => exact e [] [] ⟨.refl _,.refl _,rfl⟩
  | cons a l ih =>
    rw [divide,divide]
    exact ih fun _ _ h => congrArg₂ (· + ·) (e _ _ (h.left a)) (e _ _ (h.right a))

theorem Closed.divide (s : Closed b P) (h : ∀ p q, Split l p q → P (u p q)) :
    P (divide l u) := by
  induction l generalizing u with
  | nil => exact h [] [] ⟨.refl _,.refl _,rfl⟩
  | cons a l ih =>
    rw [Elim.divide]
    exact ih fun _ _ t => s.add (h _ _ (t.left a)) (h _ _ (t.right a))

theorem Closed.except (s : Closed b P) (h : ∀ p q, Split l p q → p ≠ [] → P (u p q)) :
    P (Elim.divide l u - u [] l) := by
  induction l generalizing u with
  | nil => rw [Elim.divide,sub_self]; exact s.zero
  | cons a l ih =>
    rw [Elim.divide,divide_add,add_sub_assoc]
    exact s.add (s.divide fun _ _ t => h _ _ (t.left a) (List.cons_ne_nil _ _))
      (ih fun _ _ t => h _ _ (t.right a))

end
end QS.CoreZero.Elim
