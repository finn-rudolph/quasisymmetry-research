module

public import QS.Proofs.CoreZeroElimSourceRate
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The two calculations of the second magnetic derivative of the transverse Laplacian. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {W : Set E3} {X : VF} {a : C} {u v : F}

theorem flux_rate_piece (x : Rot b 2 X) (s : Natural b 3 a) :
    Mod b 4 1 (dd b (fixed a*act X (dd b (phi b)))) (fixed a*act X (doubleD b (phi b))) := by
  have m := (rotB b).up (by decide : 1 ≤ 2)
  have t := magU b
  have p := Mod.product (t.dir (x.up (by decide))) s (m.up (by decide)) (by decide)
  apply p.trans
  rw [Mod,← mul_sub]
  exact (((t.dir (m.comm x (by decide))).eq (act_comm t.sm m.sm x.sm).symm).mul s).up (by decide)

theorem flux_rate (b : Background) :
    ModSix b (dd b (flux b (dd b (phi b)))) (flux b (doubleD b (phi b))) := by
  have n := (rotJx b).atime (by decide)
  have l := (rotJy b).atime (by decide)
  have p := (magU b).sm
  have u := (p.dir (rotN b).sm).mul n.sm
  have v := (p.dir (rotL b).sm).mul l.sm
  exact (ModSix.same (act_add u v b.B)).trans (ModSix.low
    (((flux_rate_piece (rotN b) n).add (flux_rate_piece (rotL b) l)).up (by decide)))

theorem double_comm₁ (b : Background) :
    ModSix b (doubleD b (lap b (phi b)))
      (dd b (lap b (dd b (phi b))) +
        twice (dd b (flux b (dd b (phi b))) - dd b (stress b (phi b)))) := by
  have u := (Lin.var (b := b) (k := 4) .u)
  have t := (magU b).up (by decide : 3 ≤ 4)
  have f := (t.flux (by decide)).sm
  have g := (u.stress (by decide)).sm
  have w := (f.sub g).add (f.sub g)
  have x := (t.lap (by decide)).sm
  have y := (lapU b).sm.dir (smoothB b)
  have m := (lap_comm u.sm).mag u t (by decide)
  have e := (act_add x w b.B).trans ((Same.refl _).add ((act_twice (f.sub g) _).trans
    ((act_sub f g b.B).add (act_sub f g b.B))))
  exact ModSix.low ((m.eq ((act_sub y (x.add w) b.B).trans ((Same.refl _).sub e))).up
    (by decide))

theorem double_comm (s : VanBlock b) :
    ModSix b (doubleD b (lap b (phi b))) (lap b (doubleD b (phi b)) +
      four (flux b (doubleD b (phi b))) - four (stress b (dd b (phi b)))) := by
  have d := (magU b).up (by decide : 3 ≤ 4)
  have p := (lap_comm d.sm).lin d
  have e := ModSix.low (Lin.up p (by decide : 4 ≤ 7))
  apply (double_comm₁ b).trans
  apply (e.add ((flux_rate b).sub s.stressD).twice).eq
  unfold four twice doubleD
  ring

theorem DD_vel (s : VanBlock b) :
    ModSix b (doubleD b (vel b b.projected (eta b))) (-(stress b (dd b (phi b)))) := by
  have a := (vel_lin b).sm.dir (smoothB b)
  have d := ((Lin.var (b := b) .u).stress (by decide : 3 ≤ 3)).sm
  have t := s.velRate.mag.eq (act_add a d b.B)
  apply (t.sub s.stressD).shift
  unfold doubleD dd
  ring

theorem from_div (hw : b.Ready W) (s : VanBlock b) (p : Natural b 4 a)
    {g : C} (q : Natural b 4 g) (e : Mod b 4 0 (lap b (phi b))
      (source b a g - twice (vel b b.projected (eta b)))) :
    ModSix b (doubleD b (lap b (phi b))) (twice (stress b (dd b (phi b))) -
      fixed (c b)*bin b a g) := by
  have m := D_of_low e
  have u := (source_lin p q).sm
  have v := (vel_lin b).sm
  have t := v.add v
  have d := double_sub (lapU b).sm (u.sub t)
  have f := (double_sub u t).trans ((Same.refl _).sub (double_add v v))
  have r := Cut.low ((m.eq (d.trans ((Same.refl _).sub f))).up (by decide : 6 ≤ 7))
  apply (r.add ((DD_source hw p q).sub (DD_vel s).twice)).shift
  unfold twice
  ring

end
end QS.CoreZero.Elim
