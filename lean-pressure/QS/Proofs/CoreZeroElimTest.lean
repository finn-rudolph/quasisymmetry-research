module

public import QS.Proofs.CoreZeroElimBudget
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! A discarded row survives prolongation. At the three highest degrees the available coefficient budgets are twelve, eleven and ten. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

structure Test (b : Background) (j d h i k : ℕ) (l : Word) : Prop extends Fits b k h i l where
  start : 10 ≤ k
  finish : k+l.length+d ≤ 27
  top : l.length+d ≤ j

structure Paid (b : Background) (P : F → Prop) (j d h i : ℕ) (u : F) : Prop where
  order : Row b d u
  all : ∀ {k l}, Test b j d h i k l → P (fr l u)

variable {b : Background} {P : F → Prop} {a : Slot} {f : C} {u v : F}
  {j d h i k n x y : ℕ} {l p q : Word}

theorem Test.relax (s : Test b j d h i k l) (e : j ≤ n) (m : h ≤ x) (t : i ≤ y) :
    Test b n d x y k l :=
  ⟨s.toFits.relax le_rfl m t,s.start,s.finish,s.top.trans e⟩

theorem Test.split (s : Test b j d h i k l) (e : Split l p q) (v : p ≠ []) :
    Test b (j-1) d h i (k+p.length) q := by
  have g := s.finish
  have t := s.top
  have r := e.2.2
  have u := List.length_pos_of_ne_nil v
  exact ⟨(s.toFits.sub e.2.1).relax (Nat.le_add_right _ _) le_rfl le_rfl,
    s.start.trans (Nat.le_add_right _ _),by omega,by omega⟩

theorem Test.cons (s : Test b j (d+1) h i k l) (g : Good b k a) :
    Test b j d (h+1) (i+1) k (a::l) := by
  have u := s.finish
  have v := s.top
  exact ⟨s.toFits.cons g,s.start,by simp only [List.length_cons]; omega,
    by simp only [List.length_cons]; omega⟩

theorem Paid.weaken (s : Paid b P j d h i u) (e : n ≤ j) (m : x ≤ h) (t : y ≤ i) :
    Paid b P n d x y u :=
  ⟨s.order,fun r => s.all (r.relax e m t)⟩

theorem Paid.sub (s : Paid b P j d h i u) (c : Closed b P) (t : Paid b P j d h i v) :
    Paid b P j d h i (u-v) :=
  ⟨s.order.sub t.order,fun a => c.eq (c.sub (s.all a) (t.all a))
    (fr_sub (s.order.sm (input b)) (t.order.sm (input b)) _).symm⟩

theorem Paid.eq (s : Paid b P j d h i u) (c : Closed b P) (e : Same b u v) :
    Paid b P j d h i v :=
  ⟨s.order.eq e,fun t => c.eq (s.all t) (e.fr _)⟩

theorem Paid.low (c : Closed b P) (s : Row b d u) (e : j ≤ 14) : Paid b P j d h i u := by
  refine ⟨s,?_⟩
  intro k l t
  exact c.low ((s.fr t.ok.live).up ((Nat.add_comm ..).le.trans (t.top.trans e)))

theorem Paid.mul_part (s : Paid b P (j-1) d h i u) (c : Closed b P)
    (t : Test b j d h i k l) (g : Natural b 10 f) (r : Split l p q) (v : p ≠ []) :
    P (fr p (fixed f) * fr q u) := by
  have m := t.ok.sub r.1
  rw [fr_fixed]
  by_cases e : q.length + d ≤ 14
  · exact c.low (((s.order.fr (t.ok.sub r.2.1).live).up
      ((Nat.add_comm ..).le.trans e)).mul (sm_take g.sm m.live))
  have w := (t.split r v).finish
  have z := t.start
  exact c.mul (s.all (t.split r v)) (((g.up z).take m (by omega) (by omega)).up (by omega))

theorem Paid.mul_lead (s : Paid b P (j-1) d h i u) (c : Closed b P)
    (t : Test b j d h i k l) (g : Natural b 10 f) :
    P (fr l (fixed f*u) - fixed f*fr l u) := by
  have w := fr_mul g.sm (s.order.sm (input b)) l
  apply c.eq _ (w.symm.sub (Same.refl _))
  exact c.except (u := fun p q => fr p (fixed f) * fr q u)
    fun _ _ r v => s.mul_part c t g r v

theorem Paid.mul (s : Paid b P j d h i u) (c : Closed b P) (g : Natural b 10 f) :
    Paid b P j d h i (fixed f*u) := by
  refine ⟨s.order.mul g.sm,?_⟩
  intro k l t
  simpa only [sub_add_cancel] using c.add
    ((s.weaken (Nat.sub_le j 1) le_rfl le_rfl).mul_lead c t g)
    (c.mul (s.all t) (g.up (by decide : 10 ≤ 12)))

theorem Paid.op_part (s : Paid b P (j-1) d (h+1) (i+1) u)
    (c : Closed b P) (t : Test b j (d+1) h i k l) (g : Good b 10 a)
    (r : Split l p q) (v : p ≠ []) : P (fr (takeSlot p a::q) u) := by
  have m := t.ok.sub r.1
  by_cases e : q.length + (d+1) ≤ 14
  · have x := ((t.ok.sub r.2.1).live).cons (sm_takeSlot g.sm m.live)
    exact c.low ((s.order.fr x).up (by simp only [List.length_cons]; omega))
  have w := (t.split r v).finish
  have z := t.start
  exact s.all ((t.split r v).cons ((g.up z).take m (by omega) (by omega)))

theorem Paid.op_lead (s : Paid b P (j-1) d (h+1) (i+1) u)
    (c : Closed b P) (t : Test b j (d+1) h i k l) (g : Good b 10 a) :
    P (fr l (op a u) - fr (a::l) u) := by
  have w := fr_op g.sm (s.order.sm (input b)) l
  apply c.eq _ (w.symm.sub (Same.refl _))
  exact c.except (u := fun p q => fr (takeSlot p a :: q) u)
    fun _ _ r v => s.op_part c t g r v

theorem Order.op (s : Row b d u) (g : SlotSm b a) : Row b (d+1) (op a u) :=
  s.fr (l := [a]) (by simpa [Live] using g)

theorem Paid.op (s : Paid b P j d (h+1) (i+1) u) (c : Closed b P) (g : Good b 10 a) :
    Paid b P j (d+1) h i (op a u) := by
  refine ⟨s.order.op g.sm,?_⟩
  intro k l t
  simpa only [sub_add_cancel] using c.add
    ((s.weaken (Nat.sub_le j 1) le_rfl le_rfl).op_lead c t g)
    (s.all (t.cons (g.up t.start)))

end
end QS.CoreZero.Elim
