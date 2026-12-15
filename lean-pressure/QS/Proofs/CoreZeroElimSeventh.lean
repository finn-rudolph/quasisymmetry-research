module

public import QS.Proofs.CoreZeroElimHighVelocity
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Row (53), obtained by one actual magnetic derivative on the working tube. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {W : Set E3} {u : F}

theorem act_six (p : Smooth b u) (X : VF) : Same b (act X (six u)) (six (act X u)) := by
  have d := (act_add (p.add p) p X).trans ((act_add p p _).add (Same.refl _))
  exact (act_twice ((p.add p).add p) X).trans (d.add d)

theorem VanBlock.seventh (s : VanBlock b) (hw : b.Ready W) : Seventh b := by
  have n := (rotN b).sm
  have t := (((phi_order b).sm (input b)).dir n).dir n
  have a := t.mul (npivot b).sm
  have d := ((vel_lin b).sm.dir n).mul (nc b).sm
  have g := ((magU b).stress (by decide)).sm
  have v := ((a.add a).add (d.add d))
  have z := ((g.add g).add g)
  have w := z.add z
  have u := (accel_lin b).lap (by decide)
  have m := (sixth_identity hw s).rate ((v.sub w).add u.sm)
  have k := (m.eq (act_add (v.sub w) u.sm b.B)).sub (s.acceleration hw).rate
  have e : Weak b (dd b (main6 b)) := k.shift (add_sub_cancel_right ..)
  have h := (act_sub v w b.B).trans (((act_add (a.add a) (d.add d) _).trans
    ((act_twice a _).add (act_twice d _))).sub (act_six g _))
  apply ((((e.eq h).sub s.highDiag.twice).sub s.highVelocity.twice).add s.highStress.six).shift
  unfold main7 diagU high dd xx four six twice thrice
  ring

theorem seventh (hw : b.Ready W) (hs : b.SmallFit W) : Seventh b :=
  (vanBlock hw hs).seventh hw

end
end QS.CoreZero.Elim
