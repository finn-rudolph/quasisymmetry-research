module

public import QS.Proofs.CoreZeroElimFirst
public import QS.Proofs.CoreZeroElimLaplace
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The transverse Laplacian commutator splits into the stress, the magnetic projection and a controlled first derivative. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {f : F} {k : ℕ}

def flux (b : Background) (f : F) :=
  fixed (atime b (jx b))*xx b f + fixed (atime b (jy b))*yy b f

theorem Lin.flux (p : Lin b k 0 f) (e : 3 ≤ k) : Lin b k 1 (flux b f) :=
  ((p.xx (by omega)).mul (((rotJx b).atime (by decide)).up e)).add
    ((p.yy (by omega)).mul (((rotJy b).atime (by decide)).up e))

theorem split_pair (s : Smooth b f) :
    SingleDir b 4 f (split2 b (N b) (jx b) f + split2 b (L b) (jy b) f -
      (flux b (dd b f) - stress b f)) := by
  have n := rotN b
  have l := rotL b
  have h : SingleDir b 4 f (xx b (yy b f) - yy b (xx b f)) :=
    (SingleDir.dir ((n.comm l (by decide)).up (by decide))).eq (act_comm s n.sm l.sm).symm
  apply (h.mul ((((rotJx b).ay (by decide)).add (nnl b)).up (by decide))).eq
  filter_upwards [ortho b] with x hx z
  obtain ⟨u,v,w⟩ := hx.rows
  simp only [split2,flux,stress,vel,xx,yy,Pi.add_apply,Pi.sub_apply,Pi.mul_apply,fixed,
    u,v,eq_sub_of_add_eq' w]
  ring

theorem lap_comm (s : Smooth b f) :
    SingleDir b 4 f (dd b (lap b f) - (lap b (dd b f) +
      twice (flux b (dd b f) - stress b f))) := by
  have n := rotN b
  have l := rotL b
  have m := smoothB b
  have a := split_first s (n.up (by decide)) (rotJx b)
  have d := split_first s (l.up (by decide)) (rotJy b)
  have t := ((a.add d).add (split_pair s)).twice
  have u : SingleDir b 4 f (act (CoreZero.bracket (jx b) (N b)) f) :=
    .dir ((rotJx b).comm (n.up (by decide)) (by decide))
  have v : SingleDir b 4 f (act (CoreZero.bracket (jy b) (L b)) f) :=
    .dir ((rotJy b).comm (l.up (by decide)) (by decide))
  have g := (act_add ((s.dir n.sm).dir n.sm) ((s.dir l.sm).dir l.sm) b.B).trans
    ((act_triple s m n.sm).add (act_triple s m l.sm))
  apply ((t.add u).add v).eq
  apply Same.symm
  apply (g.sub (Same.refl _)).eq
  unfold lap xx yy dd twice jx jy
  ring

theorem Lin.stress (p : Lin b k 0 f) (e : 3 ≤ k) : Lin b k 2 (stress b f) := by
  have x := p.xx (by omega)
  have y := p.yy (by omega)
  exact ((((x.xx (by omega)).mul ((nnn b).up e)).add
    ((y.xx (by omega)).mul ((nnl b).up e))).add
      ((x.yy (by omega)).mul ((nln b).up e))).add
        ((y.yy (by omega)).mul ((nll b).up e))

theorem commute_lap (p : Lin b 4 0 f) (t : Lin b 4 0 (dd b f)) :
    Mod b 4 1 (dd b (lap b f)) (lap b (dd b f) - twice (stress b f)) := by
  apply (((lap_comm p.sm).lin p).add (t.flux (by decide)).twice).shift
  unfold twice
  ring

end
end QS.CoreZero.Elim
