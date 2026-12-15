module

public import QS.Proofs.CoreZeroElimTwist
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Both cross terms in the second derivative of c times the normal pressure derivative. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {X : VF} {u v : F}

theorem square_prod (x : Rot b 2 X) :
    Mod b 4 1 (act X (act X (fixed (c b)*xx b (phi b))))
      (fixed (c b)*act X (act X (xx b (phi b))) +
        twice (fixed (D X (c b))*act X (xx b (phi b)))) := by
  have t := nc b
  have d := t.dir x (by decide)
  have p := (Lin.var (b := b) .u).xx (by decide : 2 ≤ 2)
  have q := p.dir x
  have k := (act_mul t.sm p.sm X).dir X
  have v := (act_add (q.sm.mul t.sm) (p.sm.mul d.sm) X).trans
    ((act_mul t.sm q.sm X).add (act_mul d.sm p.sm X))
  have w := d.dir (x.up (by decide)) (by decide)
  apply (Mod.same (k.trans v)).trans
  apply ((p.up (by decide)).mul w).shift
  unfold twice
  ring

theorem lap_product (b : Background) :
    ModSix b (lap b (fixed (c b)*xx b (phi b)))
      (fixed (c b)*lap b (xx b (phi b)) + twice (crossPart b)) := by
  have t := (square_prod (rotN b)).add (square_prod (rotL b))
  apply (ModSix.low (t.up (by decide))).eq
  unfold crossPart lap xx yy twice
  ring

theorem lap_add (s : Smooth b u) (t : Smooth b v) :
    Same b (lap b (u+v)) (lap b u + lap b v) := by
  have e (X) (p : Sm b X) := ((act_add s t X).dir X).trans
    (act_add (s.dir p) (t.dir p) X)
  apply ((e _ (rotN b).sm).add (e _ (rotL b).sm)).eq
  unfold lap xx yy
  ring

theorem lap_accel (b : Background) :
    ModSix b (lap b (doubleD b (phi b))) (lap b (accel b) -
      (fixed (c b)*lap b (xx b (phi b)) + twice (crossPart b))) := by
  have s := (magU b).sm.dir (smoothB _)
  have t := (((phi_order b).sm (input b)).dir (rotN b).sm).mul (nc b).sm
  have a := lap_product b
  have h : Cut b (lap b (accel b) - (lap b (doubleD b (phi b)) +
      lap b (fixed (c b)*xx b (phi b)))) := ModSix.same (lap_add s t)
  apply (h.neg.sub a).shift
  ring

end
end QS.CoreZero.Elim
