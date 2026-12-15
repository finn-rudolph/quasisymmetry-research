module

public import QS.Proofs.CoreZeroElimSystem
import QS.Lib.FrenetCross
import QS.Lib.Vector3
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.FDeriv.CompCLM
import Mathlib.Tactic.Module
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Apply the scalar Laplacian and the two divergences. Preserve the free U coefficient throughout. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {P : F → Prop} {u r v s : F} {j h i : ℕ}

structure Layer (j h i : ℕ) : Prop where
  lo : 15 ≤ j
  hi : j ≤ 17
  z : h < j
  y : i ≤ j
  zMin : j-7 ≤ h
  yMin : j-8 ≤ i

theorem Layer.sig (p : Layer j h i) (b : Background) : Probe b j 0 h i 10 (sig b j) :=
  sig_probe b p.lo p.hi p.zMin p.yMin

theorem Layer.pos (p : Layer j h i) : 7 ≤ h ∧ 7 ≤ i := by
  rcases p with ⟨_,_,_,_,_,_⟩
  omega

theorem System.uRep (g : System b) (a : Closed b P) (p : Layer j h i)
    (t : Floor b P (j-1) (h+1) i) :
    Rep b P j 0 h i (phi b) (U b j) := by
  obtain ⟨m,n⟩ := p.pos
  have e := adjacent (h := h) (i := i) a p.hi
    ((t .u).weaken le_rfl (by omega) (by omega))
    (fun {_} s => a.read ((g.lapU.lower a le_rfl
      (t.weaken le_rfl (by omega) (by omega))).all s.toTest))
  exact e.rep a ((t .u).weaken le_rfl (by omega) le_rfl) p.z (p.sig b)

theorem System.zRep (g : System b) (a : Closed b P) (p : Layer j h i)
    (t : Floor b P (j-1) (h+1) i)
    (q : Rep b P j 0 h i (phi b) r) :
    Rep b P j 0 h (i-1) (psi b) (fixed (ii*(c b)⁻¹)*r) := by
  obtain ⟨m,n⟩ := p.pos
  have f := p.y
  apply Rep.removeY a p.hi (by omega) ((t .z).weaken le_rfl (by omega) (by omega))
  have e : Natural b 10 (ii*(c b)⁻¹) :=
    Natural.i.mul (((nc b).inv (c_unit b)).up (by decide))
  have x := (q.weaken (show h-1+1 ≤ h by omega) (show i-1+1 ≤ i by omega)).normal a
  exact (x.mul a e).rewrite a (g.divU.lower a le_rfl (t.weaken le_rfl (by omega) (by omega)))

theorem System.wRep (g : System b) (a : Closed b P) (p : Layer j h i)
    (t : Floor b P (j-1) (h+1) i)
    (q : Rep b P j 0 h i b.projected r) :
    Rep b P j 0 h (i-1) (eta b) (fixed ii*r) := by
  obtain ⟨m,n⟩ := p.pos
  have f := p.y
  apply Rep.removeY a p.hi (by omega) ((t .w).weaken le_rfl (by omega) (by omega))
  have x := (q.weaken (show h-1+1 ≤ h by omega) (show i-1+1 ≤ i by omega)).normal a
  exact (x.mul a Natural.i).rewrite a (g.divV.lower a le_rfl
    (t.weaken le_rfl (by omega) (by omega)))

theorem Rep.toPaid (p : Rep b P j 0 h i u r) (a : Closed b P)
    (t : Floor b P (j-1) h i) (m : 0 < h) (n : 0 < i) (z : P r)
    (d : Lin b 10 0 (dd b u)) : Paid b P j 0 h i u :=
  p.promote a z m n (d.lower a le_rfl (t.weaken le_rfl (by omega) (by omega)))

theorem Rep.toPaidV (p : Rep b P j 0 h i u r) (a : Closed b P)
    (t : Floor b P (j-1) h i) (m : 0 < h) (n : 0 < i) (z : P r)
    (d : Lin b 10 0 (dd b u + v)) (w : Paid b P j 1 (h-1) (i-1) v) :
    Paid b P j 0 h i u := by
  apply p.promote a z m n
  have e := d.lower (h := h-1) (i := i-1) (j := j) a le_rfl (t.weaken le_rfl (by omega) (by omega))
  have h := e.sub a w
  rw [add_sub_cancel_right] at h
  exact h

end
end QS.CoreZero.Elim
