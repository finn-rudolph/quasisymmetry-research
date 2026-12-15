module

public import QS.Proofs.CoreZeroElimStressRate
public import QS.Proofs.CoreZeroElimSecond
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The acceleration of phi has one principal derivative. All second magnetic derivatives of order-zero terms are first order. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {a : C} {u v : F} {X : VF} {k : ℕ}

def accel (b : Background) := dd b (dd b (phi b)) + fixed (c b)*xx b (phi b)

theorem accel_lin (b : Background) : Lin b 4 0 (accel b) := by
  have m := (rotB b).up (by decide : 1 ≤ 3)
  have n := (nc b).up (by decide : 2 ≤ 3)
  have p := natOff₁ b
  have q := natOff₂ b
  have v := (Lin.var .v).mul n
  have x := (Lin.var .u).mul p
  have y := (Lin.var .z).mul q
  have a := Lin.dmul (.var .u) (magU b) p m (by decide)
  have g := Lin.dmul (.var .z) (magZ b) q m (by decide)
  have e := (Dphi b).dir b.B
  have t := (act_add (v.add x).sm y.sm b.B).trans ((act_add v.sm x.sm b.B).add (Same.refl _))
  have j := Mod.product (.var .v) n m (by decide)
  have d := ((Mod.same (e.trans t)).trans ((j.add (Mod.drop a)).add (Mod.drop g)))
  apply (Lin.add d (((magV b).mul n).up (by decide))).shift
  unfold accel dd
  ring

theorem D_of_low (p : Lin b 4 0 u) : Lin b 6 1 (dd b (dd b u)) := by
  obtain ⟨a,g,s,t,e⟩ := p.tang (by decide)
  have r := (Lin.var .u).actD (magU b) ((rotN b).up (by decide)) (by decide)
  have l := (Lin.var .u).actD (magU b) ((rotL b).up (by decide)) (by decide)
  have x := (Lin.var (b := b) .u).xx (by decide : 2 ≤ 5)
  have y := (Lin.var (b := b) .u).yy (by decide : 2 ≤ 5)
  have m := (rotB b).up (by decide : 1 ≤ 5)
  have u₁ := x.dmul (r.up (by decide)) s m (by decide)
  have u₂ := y.dmul (l.up (by decide)) t m (by decide)
  have f := (x.mul s).sm
  have g := (y.mul t).sm
  have a := (u₁.add u₂).eq (act_add f g b.B).symm
  exact ((e.dir (p.sm.dir m.sm) (f.add g) m).up (by decide)).pull a

def doubleD (b : Background) (u : F) := dd b (dd b u)

theorem double_add (s : Smooth b u) (t : Smooth b v) :
    Same b (doubleD b (u+v)) (doubleD b u + doubleD b v) :=
  ((act_add s t b.B).dir _).trans (act_add (s.dir (smoothB _)) (t.dir (smoothB _)) _)

theorem double_sub (s : Smooth b u) (t : Smooth b v) :
    Same b (doubleD b (u-v)) (doubleD b u - doubleD b v) :=
  ((act_sub s t b.B).dir _).trans (act_sub (s.dir (smoothB _)) (t.dir (smoothB _)) _)

theorem double_product (s : Lin b 4 1 u) (p : Lin b 4 1 (dd b u)) (n : Natural b 4 a) :
    Mod b 6 1 (doubleD b (fixed a*u)) (fixed a*doubleD b u) := by
  have m := (rotB b).up (by decide : 1 ≤ 4)
  have d := n.dir m (by decide)
  have t := (s.up (by decide)).dmul (p.up (by decide)) d (m.up (by decide)) (by decide)
  have k := ((act_mul n.sm s.sm b.B).dir b.B).trans
    (act_add (p.sm.mul n.sm) (s.sm.mul d.sm) _)
  apply (Mod.same k).trans
  have e := (Mod.product p n m (by decide)).up (by decide : 5 ≤ 6)
  exact (e.add (Mod.drop t)).eq (add_zero _)

theorem DD_low (x : Rot b 2 X) :
    Mod b 5 1 (doubleD b (act X (phi b))) (act X (doubleD b (phi b))) := by
  have p := (phi_order b).sm (input b)
  have m := (rotB b).up (by decide : 1 ≤ 2)
  have j := m.comm x (by decide)
  have t := magU b
  have e := ((act_swap p m.sm x.sm).dir b.B).trans
    ((act_add (t.sm.dir x.sm) (p.dir j.sm) b.B).trans
      ((act_swap t.sm m.sm x.sm).add (Same.refl _)))
  apply (Mod.same e).trans
  apply (((t.dir j).up (by decide : 3 ≤ 5)).add
    (((Lin.var .u).actD t j (by decide)).up (by decide))).shift
  unfold doubleD dd
  ring

end
end QS.CoreZero.Elim
