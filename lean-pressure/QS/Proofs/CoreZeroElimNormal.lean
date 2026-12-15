module

public import QS.Proofs.CoreZeroElimAxes
public import QS.Proofs.CoreZeroElimLower
public import QS.Proofs.CoreZeroElimLaplace
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Magnetic derivative of the divergence of V, including its normal and binormal first-order terms. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {u v : F} {X Y : VF}

theorem drift_dir (p : Rot b 2 Y) (q : Rot b 2 X) :
    Mod b 4 0 (act X (driftV b Y))
      (fixed (flow b Y b.B) * (fixed (p₁ b)*act X (phi b) + fixed (p₂ b)*act X (psi b)) +
        fixed (flow b Y (N b))*act X b.projected + fixed (flow b Y (L b))*act X (eta b)) := by
  have h := p.flow ((rotB b).up (by decide))
  have n := p.flow (rotN b)
  have l := p.flow (rotL b)
  have x := q.up (by decide : 2 ≤ 3)
  have a := Mod.product (Lin.var .u) (naturalP₁ b) x (by decide)
  have g := Mod.product (Lin.var .z) (naturalP₂ b) x (by decide)
  have c : Mod b 4 0 (act X (tangent b)) _ := (Mod.same (act_add
    ((Lin.var .u).mul (naturalP₁ b)).sm ((Lin.var .z).mul (naturalP₂ b)).sm X)).trans (a.add g)
  have d := ((Mod.product (linTang b) h x (by decide)).trans (c.mul (h.up (by decide))))
  have r := (linTang b).mul h
  have s := (Lin.var .v).mul n
  have t := (Lin.var .w).mul l
  exact (Mod.same (act_add (r.add s).sm t.sm X)).trans
    (((Mod.same (act_add r.sm s.sm X)).trans
      (d.add (Mod.product (Lin.var .v) n x (by decide)))).add
        (Mod.product (Lin.var .w) l x (by decide)))

theorem resolve_low (p : Rot b 3 X) (t : Lin b 3 0 (dd b u + v)) :
    Mod b 4 0 (act X u)
      (fixed (ax b X)*xx b u + fixed (ay b X)*yy b u - fixed (atime b X)*v) := by
  apply (Mod.same (resolveAct b X u)).trans
  apply ((t.mul (p.atime (by decide))).up (by decide : 3 ≤ 4)).shift
  ring

theorem lap_relation (b : Background) :
    Same b (lap b (phi b)) (xx b (driftV b (N b)) + yy b (driftV b (L b)) +
        act (jx b) b.projected + act (jy b) (eta b) -
        dd b (xx b b.projected + yy b (eta b))) := by
  have n := (rotN b).sm
  have l := (rotL b).sm
  have m := smoothB b
  have e := ((projected_order b).sm (input b))
  have f := ((eta_order b).sm (input b))
  have s := ((phi_order b).sm (input b))
  have a : Same b (dd b b.projected + xx b (phi b)) (driftV b (N b)) :=
    (((v_same b).dir b.B).add (Same.refl _)).trans (motionV b n)
  have g : Same b (dd b (eta b) + yy b (phi b)) (driftV b (L b)) := motionV b l
  filter_upwards [(a.symm.dir _).trans (act_add (e.dir m) (s.dir n) (N b)),
    (g.symm.dir _).trans (act_add (f.dir m) (s.dir l) (L b)),
    act_add (e.dir n) (f.dir l) b.B,act_comm e m n,act_comm f m l]
    with x h k d j o z
  simp only [lap,xx,yy,dd,jx,jy,Pi.add_apply,Pi.sub_apply,h z,k z,d z,← j z,← o z]
  ring

def sz (b : Background) := flow b (N b) b.B * p₂ b
theorem nsz (b : Background) : Natural b 3 (sz b) :=
  ((rotN b).flow ((rotB b).up (by decide))).mul (naturalP₂ b)

def source (b : Background) (a g : C) :=
  fixed a*xx b (phi b) + fixed g*yy b (phi b) + fixed (sz b)*xx b (psi b)

theorem lap_source (b : Background) :
    ∃ a g, Natural b 4 a ∧ Natural b 4 g ∧
      Mod b 4 0 (lap b (phi b)) (source b a g - twice (vel b b.projected (eta b))) := by
  obtain ⟨a,g,h,k,t⟩ := (lin_divV b).tang le_rfl
  have n := rotN b
  have l := rotL b
  have p := (n.flow ((rotB b).up (by decide))).mul (naturalP₁ b)
  have q := (rotJx b).atime (by decide)
  have r := (rotJy b).atime (by decide)
  refine ⟨_,_,((p.sub q).up (by decide)).sub h, (r.neg.up (by decide)).sub k,?_⟩
  have m := ((((drift_dir n n).add (drift_dir l l)).add
    (resolve_low (rotJx b) (magV b))).add (resolve_low (rotJy b) (magW b))).sub t
  apply ((Mod.same (lap_relation b)).trans m).trans
  apply Mod.same
  filter_upwards [ortho b] with x s z
  obtain ⟨v,w,y,j,o⟩ := s.flows
  simp only [source,vel,twice,sz,xx,yy,Pi.add_apply,Pi.mul_apply,Pi.sub_apply,Pi.neg_apply,
    fixed,o]
  rw [eq_sub_of_add_eq v,eq_sub_of_add_eq w,eq_sub_of_add_eq y,eq_sub_of_add_eq j]
  ring

end
end QS.CoreZero.Elim
