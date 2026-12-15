module

public import QS.Proofs.CoreZeroElimHighStress
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Differentiate the velocity term and the diagonal, retaining only the two highest columns of (53). -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {a : C} {u : F}

theorem VanBlock.velZero (s : VanBlock b) : VanOne b (vel b b.projected (eta b)) := by
  have n := (rotN b).up (by decide : 2 ≤ 4)
  have l := (rotL b).up (by decide : 2 ≤ 4)
  have a := VanOne.term ((nnn b).up (by decide)) s.a ((Lin.var .v).dir n)
  have d := VanOne.term ((nnl b).up (by decide)) s.d ((Lin.var .w).dir n)
  have e := VanOne.term ((nln b).up (by decide)) s.e ((Lin.var .v).dir l)
  have g := VanOne.term ((nll b).up (by decide)) s.g ((Lin.var .w).dir l)
  exact ((a.add d).add e).add g

theorem VanBlock.highVelocity (s : VanBlock b) :
    Weak b (dd b (high b (vel b b.projected (eta b))) + high b (Elim.stress b (phi b))) := by
  have n := (rotN b).up (by decide : 2 ≤ 4)
  have j := (rotJx b).up (by decide : 3 ≤ 4)
  have u := s.velZero
  have v := u.lin.sm
  have w := ((Lin.var (b := b) .u).stress (by decide : 3 ≤ 3)).sm
  have t := nc b
  have a := t.dir ((rotB b).up (by decide)) (by decide)
  have d := (s.velRate.spatial n).eq (act_add (v.dir (smoothB b)) w (N b))
  have e := ((d.add (u.spatial j)).mul (t.up (by decide))).add
    ((u.spatial n).mul (a.up (by decide)))
  apply e.eq
  apply Same.symm
  apply ((act_mul t.sm (v.dir n.sm) b.B).add (Same.refl _)).trans
  apply ((((act_swap v (smoothB b) n.sm).mul (c b)).add (Same.refl _)).add (Same.refl _)).eq
  unfold high xx jx
  ring

theorem xx_prod (p : Lin b 3 0 u) (s : Natural b 3 a) :
    Mod b 5 1 (xx b (xx b (fixed a*u))) (fixed a*xx b (xx b u)) :=
  linear_prod p ((rotN b).up (by decide)) s (by decide)

theorem xx_add {v : F} (p : Smooth b u) (q : Smooth b v) :
    Same b (xx b (xx b (u+v))) (xx b (xx b u) + xx b (xx b v)) :=
  ((act_add p q (N b)).dir (N b)).trans (act_add (p.dir (rotN b).sm) (q.dir (rotN b).sm) _)

theorem VanBlock.xxD (s : VanBlock b) :
    Weak b (xx b (xx b (dd b (phi b))) - fixed (c b)*xx b (xx b b.projected)) := by
  have n := rotN b
  have t := (nc b).up (by decide : 2 ≤ 3)
  have a := natOff₁ b
  have d := natOff₂ b
  have x := ((Lin.var .v).mul t).sm
  have y := ((Lin.var .u).mul a).sm
  have z := ((Lin.var .z).mul d).sm
  have e := (((Dphi b).dir (N b)).dir (N b)).trans
    ((xx_add (x.add y) z).trans ((xx_add x y).add (Same.refl _)))
  have k := ((xx_prod (.var .v) t).add (xx_prod (.var .u) a)).add (xx_prod (.var .z) d)
  have j := Weak.low (Lin.up ((Mod.same e).trans k) (by decide : 5 ≤ 10))
  have q := (Weak.phi2 (n.up (by decide)) (n.up (by decide))).mul (a.up (by decide))
  have r := Weak.fade (((Lin.var .z).xx (by decide)).xx (by decide)) (d.up (by decide)) s.zeroOff
  apply ((j.add q).add r).shift
  unfold xx
  ring

theorem VanBlock.highDiag (s : VanBlock b) : Weak b (dd b (diagU b) - diagV b) := by
  have n := rotN b
  have p := npivot b
  have d := p.dir ((rotB b).up (by decide)) (by decide)
  have u := (((phi_order b).sm (input b)).dir n.sm).dir n.sm
  have t := (pair_diff n n).weak (by decide)
  have v := (Weak.phi2 (n.up (by decide)) (n.up (by decide))).mul (d.up (by decide))
  apply (((t.add s.xxD).mul (p.up (by decide))).add v).eq
  apply Same.symm
  apply ((act_mul p.sm u b.B).sub (Same.refl _)).eq
  unfold diagV dd xx
  ring

end
end QS.CoreZero.Elim
