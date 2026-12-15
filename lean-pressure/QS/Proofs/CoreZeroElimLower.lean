module

public import QS.Proofs.CoreZeroElimMod
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The magnetic derivative of a zeroth-order scalar row has only two possible derivative columns. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {u v : F} {k : ℕ} {a : C}

def Tang (b : Background) (k : ℕ) (u : F) :=
  ∃ a g, Natural b k a ∧ Natural b k g ∧
    Mod b k 0 u (fixed a*xx b (phi b) + fixed g*yy b (phi b))

theorem Tang.low (s : Lin b k 0 u) : Tang b k u := by
  refine ⟨0,0,Natural.zero,Natural.zero,?_⟩
  rw [show fixed (0:C) = 0 from rfl,zero_mul,zero_mul,zero_add]
  exact Mod.drop s

theorem Tang.add (p : Tang b k u) (q : Tang b k v) : Tang b k (u+v) := by
  obtain ⟨_,_,s,t,e⟩ := p
  obtain ⟨_,_,a,d,g⟩ := q
  refine ⟨_,_,s.add a,t.add d,(e.add g).eq ?_⟩
  simp only [show ∀ a d : C, fixed (a+d) = fixed a+fixed d from fun _ _ => rfl]
  ring

theorem Tang.sub (p : Tang b k u) (q : Tang b k v) : Tang b k (u-v) := by
  obtain ⟨_,_,s,t,e⟩ := p
  obtain ⟨_,_,a,d,g⟩ := q
  refine ⟨_,_,s.sub a,t.sub d,(e.sub g).eq ?_⟩
  simp only [show ∀ a d : C, fixed (a-d) = fixed a-fixed d from fun _ _ => rfl]
  ring

theorem Tang.mul (p : Tang b k u) (q : Natural b k a) : Tang b k (fixed a*u) := by
  obtain ⟨_,_,s,t,e⟩ := p
  refine ⟨_,_,q.mul s,q.mul t,(e.mul q).eq ?_⟩
  simp only [show ∀ a d : C, fixed (a*d) = fixed a*fixed d from fun _ _ => rfl]
  ring

theorem Tang.congr (p : Tang b k u) (e : Mod b k 0 v u) : Tang b k v := by
  obtain ⟨_,_,s,t,q⟩ := p
  exact ⟨_,_,s,t,e.trans q⟩

theorem Basic.tang (p : Basic b u) (e : 3 ≤ k) : Tang b k (dd b u) := by
  cases p with
  | u => exact Tang.low ((magU b).up e)
  | z => exact Tang.low ((magZ b).up e)
  | v =>
    refine ⟨_,0,Natural.one.neg,Natural.zero,?_⟩
    rw [Mod,show fixed (-(1:C)) = -(1:F) from rfl,show fixed (0:C) = 0 from rfl,
      zero_mul,add_zero,neg_mul,one_mul,sub_neg_eq_add]
    exact (magV b).up e
  | w =>
    refine ⟨0,_,Natural.zero,Natural.one.neg,?_⟩
    rw [Mod,show fixed (-(1:C)) = -(1:F) from rfl,show fixed (0:C) = 0 from rfl,
      zero_mul,zero_add,neg_mul,one_mul,sub_neg_eq_add]
    exact (magW b).up e

theorem Lin.tang (p : Lin b k 0 u) (e : 3 ≤ k) : Tang b (k+1) (Elim.dd b u) := by
  generalize eq : 0 = n at p
  induction p with
  | var p => exact p.tang (by omega)
  | zero =>
    apply Tang.low
    apply Lin.zero.eq
    exact Eventually.of_forall fun x z => by simp [Elim.dd,act,D]
  | dir | raise => omega
  | add a d m n => exact ((m eq).add (n eq)).congr (Mod.same (act_add a.sm d.sm _))
  | sub a d m n => exact ((m eq).sub (n eq)).congr (Mod.same (act_sub a.sm d.sm _))
  | mul a d m =>
    subst_vars
    exact ((m rfl).mul (d.up (Nat.le_succ _))).congr
      (Mod.product a d ((rotB b).up (by omega)) (by omega))
  | eq _ h m => exact (m eq).congr (Mod.same (h.symm.dir _))

end
end QS.CoreZero.Elim
