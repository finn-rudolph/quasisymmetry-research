module

public import QS.Proofs.CoreZeroElimLinear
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

/-! To read off a unit on the core, retain the lower degree coefficient modulo the ideal of scalars vanishing on the core. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

def Fade (b : Background) (P : F → Prop) (u f : F) :=
  ∃ a, Regular b a ∧ Vanishes b a ∧ P (f-fixed a*u)

structure Levels (b : Background) (P Q : F → Prop) : Prop where
  small : Closed b P
  large : Closed b Q
  incl : ∀ {f}, P f → Q f
  drop : ∀ {f a}, Q f → Regular b a → Vanishes b a → P (fixed a*f)

variable {b : Background} {P Q : F → Prop} {f u r : F} {a d : C} {h i j n : ℕ}

theorem Vanishes.sub (p : Vanishes b a) (q : Vanishes b d) : Vanishes b (a-d) :=
  fun x hx => by rw [Pi.sub_apply,p x hx,q x hx,sub_self]

theorem Vanishes.mul (p : Vanishes b a) (d : C) : Vanishes b (d*a) :=
  fun x hx => by rw [Pi.mul_apply,p x hx,mul_zero]

theorem Vanishes.mul' (p : Vanishes b a) (d : C) : Vanishes b (a*d) :=
  fun x hx => by rw [Pi.mul_apply,p x hx,zero_mul]

theorem Closed.fade (p : Closed b P) (t : F) : Closed b (Fade b P t) := by
  constructor
  · intro f h
    refine ⟨0,Natural.zero,fun _ _ => rfl,?_⟩
    rw [show fixed (0:C) = 0 from rfl,zero_mul,sub_zero]
    exact p.low h
  · rintro f g ⟨a,sa,xa,ha⟩ ⟨c,sc,xc,hc⟩
    refine ⟨_,sa.sub sc,xa.sub xc,?_⟩
    rw [show fixed (a-c) = fixed a-fixed c from rfl,sub_mul,sub_sub_sub_comm]
    exact p.sub ha hc
  · rintro f a ⟨c,sc,xc,hc⟩ sa
    refine ⟨_,sa.mul sc,xc.mul _,?_⟩
    rw [show fixed (a*c) = fixed a*fixed c from rfl,mul_assoc,← mul_sub]
    exact p.mul hc sa

theorem Closed.introFade (_ : Closed b P) (t : F) (h : P f) : Fade b P t f := by
  refine ⟨0,Natural.zero,fun _ _ => rfl,?_⟩
  rwa [show fixed (0:C) = 0 from rfl,zero_mul,sub_zero]

theorem Closed.levels (p : Closed b P) (t : F) :
    Levels b (Fade b P t) (Extend b P t) := by
  refine ⟨p.fade _,p.extend _,?_,?_⟩
  · rintro _ ⟨a,s,_,k⟩
    exact ⟨a,s,k⟩
  rintro f a ⟨d,sd,h⟩ sa v
  refine ⟨_,sa.mul sd,v.mul' _,?_⟩
  rw [show fixed (a*d) = fixed a*fixed d from rfl,mul_assoc,← mul_sub]
  exact p.mul h sa

theorem Levels.flat (p : Closed b P) : Levels b P P :=
  ⟨p,p,fun s => s,fun s t _ => p.mul s t⟩

theorem Levels.fade (g : Levels b P Q) (s : Paid b P (j-1) n h i u)
    (t : Paid b Q j n h i u) (k : Natural b 10 a) (z : Vanishes b a) :
    Paid b P j n h i (fixed a*u) := by
  refine ⟨s.order.mul k.sm,?_⟩
  intro m l e
  exact g.small.back (s.mul_lead g.small e k)
    (g.drop (t.all e) (k.up (by decide)) z)

theorem Levels.top (g : Levels b P Q) (s : Paid b P (j-1) n h i u)
    (t : Rep b Q j n h i u r) (k : Natural b 10 a) (z : Vanishes b a) :
    Rep b P j n h i (fixed a*u) (fixed a*r) := by
  refine ⟨s.mul g.small k,?_⟩
  intro m l e
  have q := g.drop (t.eval e) (k.up (by decide)) z
  rw [mul_sub] at q
  apply g.small.chain _ q
  unfold readout
  rw [mul_left_comm (fixed a)]
  exact g.small.scale (s.mul_lead g.small e.toTest k) (factor_nat b)

end
end QS.CoreZero.Elim
