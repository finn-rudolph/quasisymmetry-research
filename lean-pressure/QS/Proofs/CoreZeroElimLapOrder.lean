module

public import QS.Proofs.CoreZeroElimWeakRate
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! A magnetic derivative of a Laplacian of any zeroth-order expression still has order at most two. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {u v : F} {X Y : VF} {a : C} {k n : ℕ}

theorem linear_prod (s : Lin b k n u) (x : Rot b k X) (p : Natural b k a)
    (e : 1 ≤ k) : Mod b (k+2) (n+1) (act X (act X (fixed a*u))) (fixed a*act X (act X u)) := by
  have d := p.dir x e
  have t := s.dir x
  have h := (act_mul p.sm s.sm X).dir X
  have w := (s.up (Nat.le_succ _)).mul d
  have q := h.trans (act_add (t.sm.mul p.sm) w.sm X)
  have r := (Mod.product t p x e).up (show k+1 ≤ k+2 by omega)
  have j := (w.dir (x.up (Nat.le_succ _))).up (show k+1 ≤ k+2 by omega)
  exact (Mod.same q).trans ((r.add (Mod.drop j)).eq (add_zero _))

theorem lap_prod (s : Lin b k n u) (p : Natural b k a) (e : 2 ≤ k) :
    Mod b (k+2) (n+1) (lap b (fixed a*u)) (fixed a*lap b u) := by
  have x := linear_prod s ((rotN b).up e) p (by omega)
  have y := linear_prod s ((rotL b).up e) p (by omega)
  exact (x.add y).eq (mul_add ..).symm

theorem third (x : Rot b 2 X) (y : Rot b 2 Y) :
    Mod b 4 2 (act X (act Y (act Y (phi b)))) (act Y (act Y (act X (phi b)))) := by
  have h := x.comm y (by decide)
  have d := y.up (by decide : 2 ≤ 3)
  have p := (Lin.var .u).dir h
  have t := ((p.dir d).twice.up (by decide : 3 ≤ 4)).add ((Lin.var .u).dir
    (h.comm d (by decide))).raise
  apply (Mod.same (act_triple ((phi_order b).sm (input _)) x.sm y.sm)).trans
  apply t.shift
  ring

theorem lap_dir (x : Rot b 2 X) : Lin b 4 2 (lap b (act X (phi b))) := by
  have n := rotN b
  have l := rotL b
  have u := (phi_order b).sm (input b)
  have p := ((lapU b).dir (x.up (by decide))).up (by decide : 3 ≤ 4)
  have e := p.eq (act_add ((u.dir n.sm).dir n.sm) ((u.dir l.sm).dir l.sm) X)
  exact ((third x n).add (third x l)).symm.pull e

theorem Tang.lap (s : Tang b 5 u) (t : Smooth b u) : Lin b 7 2 (lap b u) := by
  obtain ⟨a,g,p,q,e⟩ := s
  have x := (Lin.var (b := b) .u).xx (by decide : 2 ≤ 5)
  have y := (Lin.var (b := b) .u).yy (by decide : 2 ≤ 5)
  have m := (lap_prod x p (by decide)).pull (((lap_dir (rotN b)).up (by decide)).mul
    (p.up (by decide)))
  have n := (lap_prod y q (by decide)).pull (((lap_dir (rotL b)).up (by decide)).mul
    (q.up (by decide)))
  have z := (x.mul p).sm
  have w := (y.mul q).sm
  have r := (m.add n).eq (lap_add z w).symm
  have k := lap_add (Lin.sm e) (z.add w)
  rw [sub_add_cancel] at k
  exact (((Lin.lap e (by decide)).up (by decide)).add r).eq k.symm

theorem Lin.lapDorder (p : Lin b 4 0 u) : Lin b 7 2 (Elim.dd b (Elim.lap b u)) := by
  have e := (lap_comm p.sm).lin p
  have a := (p.tang (by decide)).lap (p.sm.dir (smoothB b))
  have d := p.dd (by decide)
  have n := ((rotJx b).atime (by decide)).up (by decide : 3 ≤ 4)
  have l := ((rotJy b).atime (by decide)).up (by decide : 3 ≤ 4)
  have q := (((d.xx (by decide)).mul n).add ((d.yy (by decide)).mul l)).sub (p.stress (by decide))
  exact (Mod.up e (by decide : 4 ≤ 7) |>.raise).pull (a.add (q.twice.up (by decide)))

end
end QS.CoreZero.Elim
