module

public import QS.Proofs.CoreZeroElimFading
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The acceleration has an admissible magnetic derivative of its Laplacian. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {W : Set E3} {a : C} {u : F}

theorem Admissible.dProd (p : Lin b 3 0 u) (q : Lin b 3 0 (dd b u))
    (s : Natural b 3 a) (z : Vanishes b a) : Admissible b (dd b (fixed a*u)) := by
  have m := (rotB b).up (by decide : 1 ≤ 3)
  have e := Admissible.fade (s.dir m (by decide)) (s.zeroD (by decide)) (p.up (by decide))
  have t := Admissible.fade (s.up (by decide)) z (q.up (by decide))
  exact (t.add e).eq (act_mul s.sm p.sm b.B).symm

theorem VanBlock.acceleration (s : VanBlock b) (hw : b.Ready W) :
    Admissible b (accel b) := by
  have p := natOff₁ b
  have q := natOff₂ b
  have a := Admissible.dProd (.var .u) (magU b) p s.off
  have g := Admissible.dProd (.var .z) (magZ b) q s.zeroOff
  have t := nc b
  have d := Admissible.fade ((t.dir ((rotB b).up (by decide)) (by decide)).up (by decide))
    (t.zeroD (by decide)) (.var .v)
  have v : Admissible b (fixed (c b)*driftV b (N b)) := by
    have n := rotN b
    have o := t.up (by decide : 2 ≤ 3)
    have m := o.mul (n.flow ((rotB b).up (by decide)))
    have h := Admissible.phiTerm ((m.mul (naturalP₁ b)).up (by decide))
    have l := Admissible.fade ((m.mul (naturalP₂ b)).up (by decide)) ((zeroP₂ hw).mul _)
      (.var .z)
    have x := Admissible.fade ((o.mul (n.flow n)).up (by decide)) (s.flowN.1.mul _) (.var .v)
    have y := Admissible.fade ((o.mul (n.flow (rotL b))).up (by decide))
      (s.flowN.2.mul _) (.var .w)
    apply (((h.add l).add x).add y).eq
    apply (Same.refl _).eq
    simp only [driftV,tangent,show ∀ a g : C, fixed (a*g) = fixed a*fixed g from fun _ _ => rfl]
    ring
  have e : Same b (dd b b.projected + xx b (phi b)) (driftV b (N b)) :=
    (((v_same b).dir b.B).add (Same.refl _)).trans (motionV b (rotN b).sm)
  have m := (Lin.var .v).mul (t.up (by decide : 2 ≤ 3))
  have x := (Lin.var .u).mul p
  have y := (Lin.var .z).mul q
  have k := ((Dphi b).dir b.B).trans ((act_add (m.add x).sm y.sm b.B).trans
    (((act_add m.sm x.sm _).trans ((act_mul t.sm (projected_order b |>.sm (input _)) _).add
      (Same.refl _))).add (Same.refl _)))
  apply (((v.add d).add a).add g).eq
  apply Same.symm
  apply (k.add (Same.refl _)).trans
  filter_upwards [e] with y hy z
  simp only [Pi.add_apply,Pi.mul_apply,← hy z,dd]
  ring

end
end QS.CoreZero.Elim
