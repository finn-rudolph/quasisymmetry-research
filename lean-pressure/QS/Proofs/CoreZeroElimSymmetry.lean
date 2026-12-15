module

public import QS.Proofs.CoreZeroElimMotion
public import QS.Proofs.CoreZeroElimFrozen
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

/-! Symmetric frozen slots and their linearity over the coefficients. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {f g : F} {a c : Slot} {l r : Word} {P : F → Prop}

theorem fr_swap (s : Smooth b f) (a c : Slot) (l : Word) :
    Same b (fr (a::c::l) f) (fr (c::a::l) f) := by
  have h (i j) : Same b (fr l (act (unit j) (act (unit i) f)))
      (fr l (act (unit i) (act (unit j) f))) :=
    (show Same b (act (unit j) (act (unit i) f)) (act (unit i) (act (unit j) f)) from
      s.mono fun _ t z => dConst (t z) j i).fr l
  filter_upwards [h 0 1,h 0 2,h 1 2] with x p q r z
  simp only [fr,bySlot,Pi.mul_apply,Pi.add_apply,p z,q z,r z]
  ring

theorem fr_perm (s : Smooth b f) (p : l.Perm r) : Same b (fr l f) (fr r f) := by
  induction p generalizing f with
  | nil => exact Same.refl _
  | cons a h ih =>
    have k (i) := ih (s.dir (Sm.unit i))
    exact (((k 0).mul (a 0)).add ((k 1).mul (a 1))).add ((k 2).mul (a 2))
  | swap => exact fr_swap s _ _ _
  | trans _ _ k t => exact (k s).trans (t s)

theorem fr_plus (s : Smooth b f) (t : Smooth b g) (l : Word) :
    Same b (fr l (f+g)) (fr l f + fr l g) := by
  have k := fr_sub (s.add t) t l
  rw [add_sub_cancel_right] at k
  exact k.mono fun _ h z => sub_eq_iff_eq_add.mp (h z).symm

theorem fr_add (a c : Slot) (l : Word) (f : F) :
    fr ((a+c)::l) f = fr (a::l) f + fr (c::l) f := by
  simp only [fr,bySlot,Pi.add_apply,show ∀ x y : C, fixed (x+y) = fixed x + fixed y from fun _ _ => rfl]
  ring

theorem fr_mult (k : C) (a : Slot) (l : Word) (f : F) :
    fr (mult k a::l) f = fixed k*fr (a::l) f := by
  simp only [fr,bySlot,mult,show ∀ x y : C, fixed (x*y) = fixed x * fixed y from fun _ _ => rfl]
  ring

theorem fr_congr (e : ∀ᶠ x in 𝓝ˢ b.Γ, ∀ i, a i x = c i x) (f : F) (l : Word) :
    Same b (fr (a::l) f) (fr (c::l) f) := by
  filter_upwards [e] with x hx z
  simp only [fr,bySlot,Pi.add_apply,Pi.mul_apply,fixed,hx]

theorem Closed.eq (p : Closed b P) (h : P f) (e : Same b f g) : P g :=
  p.congr h (.of_same e)

theorem Closed.total (p : Closed b P) {w : List Word} (h : ∀ l ∈ w, P (fr l f)) :
    P (total w f) := by
  induction w with
  | nil => exact p.zero
  | cons l r ih =>
    exact p.add (h _ (List.mem_cons_self ..)) (ih fun _ t => h _ (List.mem_cons_of_mem _ t))

end
end QS.CoreZero.Elim
