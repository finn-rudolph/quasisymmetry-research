module

public import QS.Proofs.CoreZeroElimPrincipal
public import QS.Proofs.CoreZeroElimBracket
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The two surviving components of a transverse harmonic Hessian, after moving both directions. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {u v : F} {a : C} {X Y : VF}

def bin (b : Background) (a g : C) :=
  fixed a*xx b (xx b (phi b)) + fixed g*yy b (xx b (phi b))

def HarmonicPair (b : Background) (u : F) :=
  ∃ a g, Natural b 7 a ∧ Natural b 7 g ∧ Mod b 7 1 u (bin b a g)

theorem HarmonicPair.low (s : Lin b 7 1 u) : HarmonicPair b u := by
  refine ⟨0,0,Natural.zero,Natural.zero,?_⟩
  rw [bin,show fixed (0:C) = 0 from rfl,zero_mul,zero_mul,zero_add]
  exact Mod.drop s

theorem HarmonicPair.sub (p : HarmonicPair b u) (q : HarmonicPair b v) :
    HarmonicPair b (u-v) := by
  obtain ⟨_,_,s,t,e⟩ := p
  obtain ⟨_,_,a,d,g⟩ := q
  refine ⟨_,_,s.sub a,t.sub d,(e.sub g).eq ?_⟩
  simp only [bin,show ∀ a d : C, fixed (a-d) = fixed a-fixed d from fun _ _ => rfl]
  ring

theorem HarmonicPair.add (p : HarmonicPair b u) (q : HarmonicPair b v) :
    HarmonicPair b (u+v) := by
  simpa only [zero_sub,sub_neg_eq_add] using p.sub ((HarmonicPair.low Lin.zero).sub q)

theorem HarmonicPair.mul (p : HarmonicPair b u) (q : Natural b 7 a) :
    HarmonicPair b (fixed a*u) := by
  obtain ⟨_,_,s,t,e⟩ := p
  refine ⟨_,_,q.mul s,q.mul t,(e.mul q).eq ?_⟩
  simp only [bin,show ∀ a d : C, fixed (a*d) = fixed a*fixed d from fun _ _ => rfl]
  ring

theorem HarmonicPair.congr (p : HarmonicPair b v) (e : Mod b 7 1 u v) : HarmonicPair b u := by
  obtain ⟨_,_,s,t,q⟩ := p
  exact ⟨_,_,s,t,e.trans q⟩

theorem swap_mod (p : Lin b 6 0 u) (s : Rot b 6 X) (t : Rot b 6 Y) :
    Mod b 7 1 (act X (act Y u)) (act Y (act X u)) :=
  ((p.up (by decide)).dir (s.comm t (by decide))).eq (act_comm p.sm s.sm t.sm).symm

theorem pairX (p : Rot b 6 X) : HarmonicPair b (act X (xx b (phi b))) := by
  have t := (Lin.var .u).actD (magU b) (rotN b |>.up (by decide)) (by decide)
  have h := (t.up (by decide : 4 ≤ 7)).mul ((p.atime (by decide)).up (by decide))
  refine ⟨_,_,(p.ax (by decide)).up (by decide),(p.ay (by decide)).up (by decide),?_⟩
  apply (Mod.same (resolveAct b X _)).trans
  unfold Mod bin
  rw [add_sub_cancel_left]
  exact h

theorem pairY (p : Rot b 6 X) : HarmonicPair b (act X (yy b (phi b))) := by
  have t := (Lin.var .u).actD (magU b) (rotL b |>.up (by decide)) (by decide)
  have h := (t.up (by decide : 4 ≤ 7)).mul ((p.atime (by decide)).up (by decide))
  have n := (p.ax (by decide)).up (by decide : 6 ≤ 7)
  have l := (p.ay (by decide)).up (by decide : 6 ≤ 7)
  have w := swap_mod (.var .u) ((rotN b).up (by decide)) ((rotL b).up (by decide))
  refine ⟨_,_,l.neg,n,?_⟩
  apply (Mod.same (resolveAct b X _)).trans
  apply (((Lin.mul w n).add (((lapU b).up (by decide)).mul l)).add h).shift
  unfold bin lap xx yy
  rw [show ∀ a : C, fixed (-a) = -fixed a from fun _ => rfl]
  ring

theorem pairDir (p : Rot b 6 X) (q : Rot b 6 Y) :
    HarmonicPair b (act X (act Y (phi b))) := by
  have a := q.ax (by decide)
  have d := q.ay (by decide)
  have h := ((magU b).up (by decide)).mul (q.atime (by decide))
  have m := ((Lin.var .u).dir (q)).sm
  have n := (Lin.var .u).dir ((rotN b).up (by decide : 2 ≤ 6))
  have l := (Lin.var .u).dir ((rotL b).up (by decide : 2 ≤ 6))
  have e : Mod b 6 0 (act Y (phi b)) (fixed (ax b Y)*xx b (phi b) + fixed (ay b Y)*yy b (phi b)) := by
    apply (Mod.same (resolveAct b Y _)).trans
    rw [Mod,add_sub_cancel_left]
    exact h
  have s := (n.mul a).sm
  have t := (l.mul d).sm
  have f := (e.dir m (s.add t) p).trans (Mod.same (act_add s t X))
  have r := (Mod.product n a p (by decide)).add (Mod.product l d p (by decide))
  exact (((pairX p).mul (a.up (by decide))).add ((pairY p).mul (d.up (by decide)))).congr
    ((f.up (by decide)).trans r)

theorem Principal.pair (p : Principal b 6 u) : HarmonicPair b u := by
  induction p with
  | low s => exact .low (s.up (by decide))
  | hess s t => exact pairDir s t
  | sub _ _ a d => exact a.sub d
  | mul _ t m => exact m.mul (t.up (by decide))
  | eq _ e m => exact m.congr (Mod.same e.symm)

end
end QS.CoreZero.Elim
