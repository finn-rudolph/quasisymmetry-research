module

public import QS.Proofs.CoreZeroElimFirstPair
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

/-! Solve the Laplacian for Dφ first. The only inversion to recover v is the normal force c. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {P : F → Prop} {u r v s : F} {j h i : ℕ}

theorem Rep.resample (p : Rep b P j 0 h i u r) (a : Closed b P)
    (e : Layer j h i) : Rep b P j 0 h i u (pick b j u) := by
  apply p.change a
  simpa only [neg_sub,pick,readout] using a.neg (p.eval (e.sig b))

theorem System.dRep (g : System b) (a : Closed b P) (p : Layer j h i)
    (t : Floor b P (j-1) (h+1) i)
    (q : ∀ {l}, Probe b j 2 (h-1) (i-2) 10 l → P (readout l (stress b (phi b)))) :
    Rep b P j 0 h i (dd b (phi b)) (pick b j (dd b (phi b))) := by
  obtain ⟨m,n⟩ := p.pos
  have r : Paid b P (j-1) 0 (h+1) i (dd b (phi b)) := g.magU.paid a le_rfl t
  have k := g.lapD.lower (j := j) (h := h-1) (i := i-2) a le_rfl
    (t.weaken le_rfl (by omega) (by omega))
  have e : Adjacent b P j h i (dd b (phi b)) := by
    apply adjacent a p.hi (r.weaken le_rfl (by omega) (by omega))
    intro l s
    have y (f : F) (h : Smooth b f) : Smooth b (lapZ b f) :=
      ((h.op (Good.z b).sm).op (Good.z b).sm).sub ((h.op (Good.y b).sm).op (Good.z b).sm)
    have z := y _ g.magU.sm
    have o : Smooth b (stress b (phi b)) := by
      simpa only [sub_sub_cancel] using z.sub g.lapD.sm
    exact a.read (a.back (a.eq (k.all s.toTest) (fr_sub z o l)) (a.unread (q s)))
  exact e.rep a (r.weaken le_rfl (by omega) le_rfl) p.z (p.sig b)

theorem System.vRep (g : System b) (a : Closed b P) (p : Layer j h i)
    (t : Floor b P (j-1) (h+1) i)
    (q : ∀ {l}, Probe b j 2 (h-1) (i-2) 10 l → P (readout l (stress b (phi b))))
    (x : Rep b P j 0 h i (phi b) r) (y : Rep b P j 0 h i (psi b) s) :
    Rep b P j 0 h i b.projected (Vj b j) := by
  obtain ⟨d,e,hd,he,eq⟩ := g.d
  have h := (g.dRep a p t q).eq a eq
  have k := ((h.sub a (y.mul a he)).sub a (x.mul a hd)).mul a
    (((nc b).inv (c_unit b)).up (by decide))
  rw [add_sub_cancel_right,add_sub_cancel_right] at k
  have w : Same b (fixed (c b)⁻¹ * (fixed (c b)*b.projected)) b.projected := by
    filter_upwards [(c_unit b).near (nc b).sm] with x hx z
    exact inv_mul_cancel_left₀ hx _
  exact (k.eq a w).resample a p

theorem System.vRep_next (g : System b) (a : Closed b P) (p : Layer j h i)
    (t : Floor b P (j-1) (h+1) i)
    (x : Rep b P j 0 (h+1) (i+1) (phi b) r) (y : Rep b P j 0 h i (psi b) s)
    (k : P (fixed (lam b)*r)) :
    Rep b P j 0 h i b.projected (Vj b j) := by
  obtain ⟨m,n⟩ := p.pos
  have z := (x.weaken (show h-1+2 ≤ h+1 by omega) (show i-2+2 ≤ i+1 by omega)).stress a
  exact g.vRep a p t (fun l => a.back (z.eval l) k)
    (x.weaken (Nat.le_succ _) (Nat.le_succ _)) y

end
end QS.CoreZero.Elim
