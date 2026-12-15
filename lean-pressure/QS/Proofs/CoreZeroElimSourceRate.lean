module

public import QS.Proofs.CoreZeroElimAcceleration
public import QS.Proofs.CoreZeroElimAlignment
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Two ways of differentiating the first-order part of the Laplacian equation, with matching Hessian terms. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {W : Set E3} {a g : C} {u v f w : F} {X : VF}

theorem DD_term (x : Rot b 2 X) (p : Natural b 4 a) :
    ModSix b (doubleD b (fixed a*act X (phi b)))
      (-(fixed (c b)*(fixed a*act X (xx b (phi b))))) := by
  have d := (Lin.var .u).actD (magU b) (x.up (by decide)) (by decide)
  have m := (double_product ((Lin.var .u).dir (x.up (by decide))) d p)
  have h := (DD_low x).mul (p.up (by decide))
  apply (ModSix.low ((m.trans (h.up (by decide))).up (by decide))).trans
  have t := (accel_lin b).dir (x.up (by decide))
  have q := ((Lin.var (b := b) .u).xx (by decide : 2 ≤ 3))
  have r := (nc b).up (by decide : 2 ≤ 3)
  have k := (Mod.product q r (x.up (by decide)) (by decide)).symm
  have e := t.eq (act_add ((magU b).sm.dir (smoothB b)) (q.sm.mul r.sm) X)
  apply Cut.low
  apply (((Lin.add e k).mul p).up (by decide : 4 ≤ 7)).shift
  unfold doubleD dd
  ring

theorem DD_side (hw : b.Ready W) :
    Cut b (doubleD b (fixed (sz b)*xx b (psi b))) := by
  have n := (rotN b).up (by decide : 2 ≤ 3)
  have d := (Lin.var .z).actD (magZ b) n (by decide)
  have m := (double_product ((Lin.var .z).dir (n.up (by decide))) d
    ((nsz b).up (by decide)))
  have t := Cut.hess (d.mag1 (by decide)) ((nsz b).up (by decide)) (zeroSz hw)
  apply ((Cut.low (Lin.up m (by decide : 6 ≤ 7))).add t).shift
  unfold doubleD xx
  ring

theorem DD_source (hw : b.Ready W) (p : Natural b 4 a) (q : Natural b 4 g) :
    ModSix b (doubleD b (source b a g)) (-(fixed (c b)*bin b a g)) := by
  have s := DD_term (rotN b) p
  have t := DD_term (rotL b) q
  have n := (rotN b).sm
  have l := (rotL b).sm
  have u := (phi_order b).sm (input b)
  have x := (u.dir n).mul p.sm
  have y := (u.dir l).mul q.sm
  have w := (((psi_order b).sm (input b)).dir n).mul (nsz b).sm
  have k := (double_add (x.add y) w).trans ((double_add x y).add (Same.refl _))
  apply (ModSix.same k).trans
  apply ((s.add t).add (ModSix.drop (DD_side hw))).eq
  unfold bin xx yy
  ring

theorem X_source (hw : b.Ready W) (p : Natural b 4 a) (q : Natural b 4 g) :
    ModSix b (xx b (source b a g)) (bin b a g) := by
  have n := (rotN b).up (by decide : 2 ≤ 4)
  have l := (rotL b).up (by decide : 2 ≤ 4)
  have u := (Lin.var .u).dir n
  have v := (Lin.var .u).dir l
  have w := (Lin.var .z).dir n
  have t := (nsz b).up (by decide : 3 ≤ 4)
  have x := u.sm.mul p.sm
  have y := v.sm.mul q.sm
  have z := w.sm.mul t.sm
  have e := (act_add (x.add y) z (N b)).trans ((act_add x y _).add (Same.refl _))
  have m := ((Mod.product u p n (by decide)).add (Mod.product v q n (by decide))).add
    (Mod.product w t n (by decide))
  have j := swap_mod (.var .u) (n.up (by decide)) (l.up (by decide))
  apply (ModSix.same e).trans
  apply (ModSix.low (m.up (by decide))).trans
  have r := ModSix.drop (Cut.side (t.up (by decide)) (zeroSz hw))
  exact (((ModSix.refl _).add (ModSix.low (j.mul (q.up (by decide))))).add r).eq (add_zero _)

end
end QS.CoreZero.Elim
