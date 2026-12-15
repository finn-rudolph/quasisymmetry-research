module

public import QS.Proofs.CoreZeroElimDoubleLap
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Two different sources for the nonzero diagonal of (52). Four flux terms produce eight pivots and two product rules use six. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {W : Set E3} {u : F} {X : VF}

theorem acc_piece (n : Rot b 2 X) :
    Mod b 4 1 (act X (doubleD b (phi b))) (-(fixed (c b)*act X (xx b (phi b)))) := by
  have x := n.up (by decide : 2 ≤ 3)
  have h := (nc b).up (by decide : 2 ≤ 3)
  have p := (Lin.var (b := b) .u).xx (by decide : 2 ≤ 3)
  have w := (accel_lin b).dir (x.up (by decide))
  have t := w.eq (act_add ((magU b).sm.dir (smoothB b)) (p.sm.mul h.sm) X)
  apply (t.sub (Mod.product p h x (by decide))).shift
  unfold doubleD dd
  ring

theorem flux_main (hw : b.Ready W) :
    ModSix b (flux b (doubleD b (phi b))) (twice (diagU b)) := by
  have n := ((rotJx b).atime (by decide)).up (by decide : 3 ≤ 4)
  have l := ((rotJy b).atime (by decide)).up (by decide : 3 ≤ 4)
  have h := ((acc_piece (rotN b)).mul n).add ((acc_piece (rotL b)).mul l)
  apply (ModSix.low (h.up (by decide))).trans
  have c' := (nc b).up (by decide : 2 ≤ 4)
  have t := (npivot b).up (by decide : 2 ≤ 4)
  have a := (n.mul c').neg.sub (t.add t)
  have z : Vanishes b (-(atime b (jx b)*c b) - (pivot b + pivot b)) := by
    intro x hx
    simp only [Pi.sub_apply,Pi.neg_apply,Pi.mul_apply,Pi.add_apply,timeN hw hx,pivot,Pi.inv_apply]
    ring
  have x := (rotN b).up (by decide : 2 ≤ 6)
  have y := (rotL b).up (by decide : 2 ≤ 6)
  have p := Cut.hess (.hess x x) (a.up (by decide)) z
  have q := Cut.hess (.hess y x) ((l.mul c').neg.up (by decide)) ((timeL hw).mul' _).neg
  apply (p.add q).shift
  simp only [diagU,twice,xx,show ∀ f g : C, fixed (f+g) = fixed f+fixed g from fun _ _ => rfl,
    show ∀ f g : C, fixed (f-g) = fixed f-fixed g from fun _ _ => rfl,
    show ∀ f g : C, fixed (f*g) = fixed f*fixed g from fun _ _ => rfl,
    show ∀ f : C, fixed (-f) = -fixed f from fun _ => rfl]
  ring

def crossPart (b : Background) := fixed (D (N b) (c b))*xx b (xx b (phi b)) +
  fixed (D (L b) (c b))*yy b (xx b (phi b))

theorem cross_main (hw : b.Ready W) (s : VanBlock b) :
    ModSix b (crossPart b) (thrice (diagU b)) := by
  have c' := nc b
  have t := npivot b
  have a := (c'.dir (rotN b) (by decide)).sub (((t.add t).add t).up (by decide))
  have z : Vanishes b (D (N b) (c b) - (pivot b+pivot b+pivot b)) := by
    intro x hx
    simp only [Pi.sub_apply,Pi.add_apply,s.dcN hw hx]
    ring
  have x := (rotN b).up (by decide : 2 ≤ 6)
  have y := (rotL b).up (by decide : 2 ≤ 6)
  have p := Cut.hess (.hess x x) (a.up (by decide)) z
  have q := Cut.hess (.hess y x) ((c'.dir (rotL b) (by decide)).up (by decide)) (s.dcL hw)
  apply (p.add q).shift
  simp only [diagU,thrice,crossPart,xx,yy,
    show ∀ f g : C, fixed (f+g) = fixed f+fixed g from fun _ _ => rfl,
    show ∀ f g : C, fixed (f-g) = fixed f-fixed g from fun _ _ => rfl]
  ring

end
end QS.CoreZero.Elim
