module

public import QS.Proofs.CoreZeroElimVelocity
public import QS.Proofs.CoreZeroElimNormal
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The fourth Laplacian relation. Magnetic differentiation changes the velocity stress to minus the pressure stress. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {k : ℕ} {a g : C}

theorem source_lin (p : Natural b 4 a) (q : Natural b 4 g) : Lin b 4 1 (source b a g) :=
  ((((Lin.var .u).xx (by decide)).mul p).add (((Lin.var .u).yy (by decide)).mul q)).add
    (((Lin.var .z).xx (by decide)).mul ((nsz b).up (by decide)))

theorem source_D (p : Natural b 4 a) (q : Natural b 4 g) : Lin b 5 1 (dd b (source b a g)) := by
  have x : SingleDir b 4 (phi b) (xx b (phi b)) := .dir ((rotN b).up (by decide))
  have y : SingleDir b 4 (phi b) (yy b (phi b)) := .dir ((rotL b).up (by decide))
  have z : SingleDir b 4 (psi b) (xx b (psi b)) := .dir ((rotN b).up (by decide))
  have u := (x.mul p).add (y.mul q)
  have v := z.mul ((nsz b).up (by decide))
  exact ((u.mag (.var .u) ((magU b).up (by decide)) (by decide)).add
    (v.mag (.var .z) ((magZ b).up (by decide)) (by decide))).eq
      (act_add (u.lin (.var .u)).sm (v.lin (.var .z)).sm _).symm

theorem lap_DD (s : VanBlock b) :
    Mod b 5 1 (dd b (lap b (phi b))) (twice (stress b (phi b))) := by
  obtain ⟨a,g,p,q,t⟩ := lap_source b
  have v := vel_lin b
  have u := source_lin p q
  have w := (lapU b).sm
  have e := t.dir w (u.sm.sub v.twice.sm) ((rotB b).up (by decide))
  have k := (act_sub u.sm v.twice.sm b.B).trans
    ((Same.refl _).sub (act_twice v.sm b.B))
  apply ((e.up (by decide : 4 ≤ 5)).trans (Mod.same k)).trans
  apply ((source_D p q).sub (s.velRate.lin.up (by decide)).twice).shift
  unfold twice dd
  ring

theorem lapD (s : VanBlock b) :
    Lin b 10 1 (lapZ b (dd b (phi b)) - stress b (phi b)) := by
  have d := magU b
  have h := (commute_lap (.var .u) (d.up (by decide))).up (by decide : 4 ≤ 5)
  have e := h.symm.trans (lap_DD s)
  have t := (lap_err d le_rfl).up (by decide : 3 ≤ 5)
  apply Lin.up (k := 5) _ (by decide)
  apply Lin.halve
  apply Lin.halve
  apply (t.add e).shift
  unfold four twice
  ring

end
end QS.CoreZero.Elim
