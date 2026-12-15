module

public import QS.Proofs.CoreZeroElimDiagonalCore
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The spatial Laplacian commutator. The transverse projections of [L,N] vanish but its magnetic part need not vanish. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {W : Set E3} {X : VF} {u v : F}

theorem twist_der (hw : b.Ready W) (s : VanBlock b) :
    Cut b (yy b (act (twist b) (phi b))) := by
  have t := rotTwist b
  have n := t.ax (by decide)
  have l := t.ay (by decide)
  have q := t.atime (by decide)
  have a := (Lin.var (b := b) .u).xx (by decide : 2 ≤ 3)
  have d := (Lin.var (b := b) .u).yy (by decide : 2 ≤ 3)
  have g := (magU b).mul q
  have x := (a.mul n).sm
  have y := (d.mul l).sm
  have e := ((resolveAct b (twist b) (phi b)).dir (L b)).trans
    ((act_add (x.add y) g.sm _).trans ((act_add x y _).add (Same.refl _)))
  have m := (rotL b).up (by decide : 2 ≤ 3)
  have p := ((Mod.product a n m (by decide)).add
    (Mod.product d l m (by decide))).add (Mod.drop ((g.dir m).up (by decide)))
  have w := m.up (by decide : 3 ≤ 6)
  obtain ⟨v,j⟩ := s.twist_ax hw
  have r := Cut.hess (.hess w ((rotN b).up (by decide))) (n.up (by decide)) v
  have z := Cut.hess (.hess w w) (l.up (by decide)) j
  apply ((Cut.low (Lin.up (Mod.same e |>.trans p) (by decide : 4 ≤ 7))).add (r.add z)).shift
  unfold yy xx
  ring

theorem lap_twist (hw : b.Ready W) (s : VanBlock b) :
    ModSix b (lap b (xx b (phi b))) (xx b (lap b (phi b))) := by
  have n := (rotN b).sm
  have l := (rotL b).sm
  have t := rotTwist b
  have u := (phi_order b).sm (input b)
  have m := twist_der hw s
  have h := (Lin.var (b := b) .u).dir (t.comm ((rotL b).up (by decide)) (by decide))
  have j := (act_comm u t.sm l).symm
  have v := Cut.low ((h.eq j).up (by decide))
  have p := ((act_swap u l n).dir (L b)).trans (act_add ((u.dir l).dir n) (u.dir t.sm) _)
  have d := act_swap (u.dir l) l n
  have e := act_add ((u.dir n).dir n) ((u.dir l).dir l) (N b)
  apply (m.twice.add v).eq
  filter_upwards [p,d,e] with x a g k z
  simp only [twice,lap,xx,yy,Pi.add_apply,Pi.sub_apply,a z,g z,k z,twist]
  ring

theorem lap_X (hw : b.Ready W) (s : VanBlock b) (a g : C)
    (p : Natural b 4 a) (q : Natural b 4 g) (t : Mod b 4 0 (lap b (phi b))
      (source b a g - twice (vel b b.projected (eta b)))) :
    ModSix b (lap b (xx b (phi b)))
      (bin b a g - twice (xx b (vel b b.projected (eta b)))) := by
  have u := (source_lin p q).sm
  have v := (vel_lin b).sm
  have d := v.add v
  have j := t.dir (lapU b).sm (u.sub d) ((rotN b).up (by decide))
  have e := (act_sub u d (N b)).trans ((Same.refl _).sub (act_twice v _))
  exact (((lap_twist hw s).trans (ModSix.low (j.up (by decide)))).trans (ModSix.same e)).trans
    ((X_source hw p q).sub (ModSix.refl _))

end
end QS.CoreZero.Elim
