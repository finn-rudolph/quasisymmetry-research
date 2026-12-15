module

public import QS.Proofs.CoreZeroElimHarmonic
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

/-! Divergence removes one −iY slot. The missing harmonic coefficient and all lower expressions stay inside the chosen module. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {P : F → Prop} {u r v s : F} {j d h i k m n : ℕ}

theorem Rep.add (p : Rep b P j d h i u r) (a : Closed b P) (q : Rep b P j d h i v s) :
    Rep b P j d h i (u+v) (r+s) := by
  refine ⟨p.lower.add a q.lower,?_⟩
  intro _ l t
  have g := (fr_plus (p.lower.order.sm (input b)) (q.lower.order.sm (input b)) l).mul factor
  apply a.eq _ (g.symm.sub (Same.refl _))
  rw [mul_add,add_sub_add_comm]
  exact a.add (p.eval t) (q.eval t)

theorem Rep.rewrite (p : Rep b P j d h i u r) (a : Closed b P)
    (e : Paid b P j d h i (v-u)) : Rep b P j d h i v r := by
  have m := (e.zeroRep a).add a p
  rwa [sub_add_cancel,zero_add] at m

theorem Rep.side (p : Rep b P j d (h+1) (i+1) u r) (a : Closed b P) :
    Rep b P j (d+1) h i (act (L b) u) (fixed ii*r) := by
  have t := (p.step a ((Good.y b).up (by decide)) (.inr (.inl rfl))).mul a
    (show Natural b 10 ii from Natural.i)
  apply t.eq a
  rw [op_y]
  exact Eventually.of_forall fun x z => by
    simp only [fixed,Pi.mul_apply,Pi.neg_apply,ii,← mul_assoc,mul_neg,Complex.I_mul_I]
    ring

theorem Rep.removeY (a : Closed b P) (w : j ≤ 17) (d : i < j)
    (t : Paid b P (j-1) 0 h (i+1) u) (p : Rep b P j 1 (h-1) i (op (yo b) u) r) :
    Rep b P j 0 h i u r := by
  apply powers_rep a (t.weaken le_rfl le_rfl (Nat.le_succ _))
  intro m n e y z
  obtain ⟨n,rfl⟩ : ∃ l, n = l+1 := ⟨n-1,by omega⟩
  have s := powers_probe (b := b) (m := m) (n := n) (d := 1) (j := j)
    (i := i) (h := h-1) (by omega) y (by omega) w
  have q := (t.weaken le_rfl (show h-1+1 ≤ h by omega) le_rfl).op_lead a s.toTest ((Good.y b).up (by decide))
  have g := a.sub (p.eval s) (a.scale q (factor_nat b))
  have r₀ : ∀ x y z : F, x-y-(x-z) = z-y := fun x y z => by ring
  rw [readout,r₀] at g
  exact a.eq g ((readout_perm (t.order.sm (input _)) (powers_y b m n)).symm.sub (Same.refl _))

theorem Rep.lapZ (p : Rep b P j d (h+2) (i+2) u r) (a : Closed b P) :
    Rep b P j (d+2) h i (lapZ b u) 0 := by
  have g := (Good.z b).up (by decide : 2 ≤ 10)
  have f := (Good.y b).up (by decide : 2 ≤ 10)
  have v := (p.step a g (.inl rfl)).step a g (.inl rfl)
  have w := (p.step a f (.inr (.inl rfl))).step a g (.inl rfl)
  have e := v.sub a w
  rw [sub_self] at e
  exact e

end
end QS.CoreZero.Elim
