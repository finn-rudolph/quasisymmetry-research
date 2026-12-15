module

public import QS.Proofs.CoreZeroElimCore
public import QS.Proofs.CoreZeroElimBracket
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Magnetic derivative of the velocity stress, with vanishing coefficients on all first-order errors. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

/-- First-order terms whose principal coefficients all vanish on the core. -/
inductive VanOne (b : Background) : F → Prop
  | term {a : C} {f : F} (p : Natural b 4 a) (z : Vanishes b a) (s : Lin b 4 1 f) :
      VanOne b (fixed a*f)
  | add {f g : F} (s : VanOne b f) (t : VanOne b g) : VanOne b (f+g)
  | eq {f g : F} (s : VanOne b f) (e : Same b f g) : VanOne b g

variable {b : Background} {f g u v : F} {a : C} {k : ℕ} {X : VF}

theorem VanOne.lin (p : VanOne b f) : Lin b 4 1 f := by
  induction p with
  | term h _ s => exact s.mul h
  | add _ _ s t => exact s.add t
  | eq _ e s => exact s.eq e

theorem VanOne.collect (p : VanOne b (dd b f+u)) (q : VanOne b (dd b g+v))
    (s : Smooth b f) (t : Smooth b g) : VanOne b (dd b (f+g)+(u+v)) :=
  (p.add q).eq (((act_add s t b.B).add (Same.refl _)).eq (add_add_add_comm ..)).symm

theorem vel_term (p : Lin b 3 0 f) (s : Lin b 3 0 (dd b f + g))
    (t : Smooth b g) (x : Rot b 2 X) (h : Natural b 3 a) (z : Vanishes b a) :
    VanOne b (dd b (fixed a*act X f) + fixed a*act X g) := by
  have m := (rotB b).up (by decide : 1 ≤ 2)
  have q := p.dir (x.up (by decide))
  have r := s.dir (x.up (by decide))
  have j := p.dir (m.comm x (by decide))
  have u := VanOne.term (h.up (by decide)) z ((r.add j).up (by decide))
  have v := VanOne.term (h.dir (m.up (by decide)) (by decide)) (h.zeroD (by decide))
    (q.up (by decide))
  apply (u.add v).eq
  apply Same.symm
  apply ((act_mul h.sm q.sm b.B).add (Same.refl _)).trans
  filter_upwards [act_add (p.sm.dir m.sm) t X,act_swap p.sm m.sm x.sm] with y sy ty w
  simp only [dd,Pi.add_apply,Pi.mul_apply,sy w,ty w]
  ring

theorem vel_lin (b : Background) : Lin b 3 1 (vel b b.projected (eta b)) :=
  ((((Lin.var .v).xx (by decide)).mul (nnn b)).add
    (((Lin.var .w).xx (by decide)).mul (nnl b)) |>.add
    (((Lin.var .v).yy (by decide)).mul (nln b)) |>.add
    (((Lin.var .w).yy (by decide)).mul (nll b)))

theorem VanBlock.velRate (s : VanBlock b) :
    VanOne b (dd b (vel b b.projected (eta b)) + Elim.stress b (phi b)) := by
  have n := rotN b
  have l := rotL b
  have p := (phi_order b).sm (input b)
  have a := vel_term (.var .v) (magV b) (p.dir n.sm) n (nnn b) s.a
  have d := vel_term (.var .w) (magW b) (p.dir l.sm) n (nnl b) s.d
  have e := vel_term (.var .v) (magV b) (p.dir n.sm) l (nln b) s.e
  have g := vel_term (.var .w) (magW b) (p.dir l.sm) l (nll b) s.g
  have v := (projected_order b).sm (input b)
  have w := (eta_order b).sm (input b)
  have x := (v.dir n.sm).mul (nnn b).sm
  have y := (w.dir n.sm).mul (nnl b).sm
  have u := (v.dir l.sm).mul (nln b).sm
  have t := (w.dir l.sm).mul (nll b).sm
  exact ((a.collect d x y).collect e (x.add y) u).collect g ((x.add y).add u) t

end
end QS.CoreZero.Elim
