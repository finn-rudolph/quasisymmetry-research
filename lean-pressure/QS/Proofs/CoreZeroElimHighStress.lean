module

public import QS.Proofs.CoreZeroElimAccelRate
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The two third-order terms of the differentiated stress cancel after commuting a single normal derivative. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {X Y : VF} {a : C} {u v : F}

/-- Move the normal derivative across a mixed pair at the cost of order two. -/
theorem triple_swap (x : Rot b 2 X) (y : Rot b 2 Y) :
    Mod b 4 2 (act X (act Y (xx b (phi b)))) (xx b (act X (act Y (phi b)))) := by
  have n := rotN b
  have p := (phi_order b).sm (input b)
  have j := y.comm n (by decide)
  have r := x.comm n (by decide)
  have h := ((Lin.var .u).dir j).dir (x.up (by decide))
  have t := ((Lin.var .u).dir (y.up (by decide : 2 ≤ 3))).dir r
  have e := ((act_swap p y.sm n.sm).dir X).trans ((act_add
    ((p.dir y.sm).dir n.sm) (p.dir j.sm) _).trans
      ((act_swap (p.dir y.sm) x.sm n.sm).add (Same.refl _)))
  apply (Mod.same e).trans
  apply ((t.add h).up (by decide : 3 ≤ 4)).shift
  unfold xx
  ring

theorem accel_hess (x : Rot b 2 X) (y : Rot b 2 Y) :
    Lin b 4 2 (act X (act Y (doubleD b (phi b))) + fixed (c b)*xx b (act X (act Y (phi b)))) := by
  have t := acc_piece y
  have a := (magU b).sm.dir (smoothB b)
  have p := (Lin.var (b := b) .u).xx (by decide : 2 ≤ 3)
  have h := (nc b).up (by decide : 2 ≤ 3)
  have w := (p.dir (y.up (by decide))).mul h
  have q := Mod.product (p.dir (y.up (by decide))) h (x.up (by decide)) (by decide)
  rw [Mod,sub_neg_eq_add] at t
  have d := (t.dir (x.up (by decide))).eq (act_add (a.dir y.sm) w.sm X)
  have r := (triple_swap x y).mul (h.up (by decide))
  apply ((d.sub q).sub r).shift
  unfold doubleD dd xx
  ring

theorem stress_pair (x : Rot b 2 X) (y : Rot b 2 Y) :
    Lin b 4 2 (dd b (act X (act Y (dd b (phi b)))) +
      fixed (c b)*xx b (act X (act Y (phi b)))) := by
  have t := magU b
  have m := (rotB b).up (by decide : 1 ≤ 2)
  have a := (t.dir (m.comm y (by decide))).dir (x.up (by decide))
  have d := (t.dir (y.up (by decide))).dir (m.comm x (by decide))
  have j := act_pair t.sm x.sm y.sm
  apply (((accel_hess x y).add (a.up (by decide))).add (d.up (by decide))).eq
  apply Same.symm
  apply (j.add (Same.refl _)).eq
  unfold doubleD dd
  ring

def high (b : Background) (u : F) := fixed (c b)*xx b u

theorem high_pair (x : Rot b 2 X) (y : Rot b 2 Y) (p : Natural b 3 a) (z : Vanishes b a) :
    Weak b (dd b (fixed a*act X (act Y (dd b (phi b)))) +
      high b (fixed a*act X (act Y (phi b)))) := by
  have c' := (nc b).up (by decide : 2 ≤ 10)
  have u := ((magU b).dir (y.up (by decide))).dir (x.up (by decide))
  have v := ((phi_order b).sm (input b) |>.dir y.sm).dir x.sm
  have m := p.dir ((rotB b).up (by decide)) (by decide)
  have n := p.dir ((rotN b).up (by decide)) (by decide)
  have d := Weak.fade (u.up (by decide)) (m.up (by decide)) (p.zeroD (by decide))
  have t := Weak.fade ((stress_pair x y).up (by decide)) (p.up (by decide)) z
  have k := ((Weak.phi2 (x.up (by decide)) (y.up (by decide))).mul (n.up (by decide))).mul c'
  apply ((t.add d).add k).eq
  apply Same.symm
  apply ((act_mul p.sm u.sm b.B).add ((act_mul p.sm v (N b)).mul (c b))).eq
  unfold xx dd
  ring

theorem high_collect (p : Weak b (dd b u + high b v)) {f g : F}
    (q : Weak b (dd b f + high b g)) (s : Smooth b u) (t : Smooth b v)
    (m : Smooth b f) (n : Smooth b g) : Weak b (dd b (u+f) + high b (v+g)) := by
  apply (p.add q).eq
  apply Same.symm
  apply ((act_add s m b.B).add ((act_add t n (N b)).mul (c b))).eq
  unfold high dd xx
  ring

theorem VanBlock.highStress (s : VanBlock b) :
    Weak b (dd b (Elim.stress b (dd b (phi b))) + high b (Elim.stress b (phi b))) := by
  have n := rotN b
  have l := rotL b
  have a := high_pair n n (nnn b) s.a
  have d := high_pair n l (nnl b) s.d
  have e := high_pair l n (nln b) s.e
  have g := high_pair l l (nll b) s.g
  have m := (phi_order b).sm (input b)
  have t := (magU b).sm
  have pair (v : F) (o : Smooth b v) (X Y : VF) (x : Sm b X) (y : Sm b Y)
      (h : C) (p : Sm b h) := ((o.dir y).dir x).mul p
  have x := pair _ t _ _ n.sm n.sm _ (nnn b).sm
  have y := pair _ m _ _ n.sm n.sm _ (nnn b).sm
  have z := pair _ t _ _ n.sm l.sm _ (nnl b).sm
  have w := pair _ m _ _ n.sm l.sm _ (nnl b).sm
  have r := pair _ t _ _ l.sm n.sm _ (nln b).sm
  have i := pair _ m _ _ l.sm n.sm _ (nln b).sm
  have j := pair _ t _ _ l.sm l.sm _ (nll b).sm
  have k := pair _ m _ _ l.sm l.sm _ (nll b).sm
  exact high_collect (high_collect (high_collect a d x y z w) e (x.add z) (y.add w) r i)
    g ((x.add z).add r) ((y.add w).add i) j k

end
end QS.CoreZero.Elim
