module

public import QS.Proofs.CoreZeroElimPressure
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

/-! All second-order columns except the specified principal terms vanish in the filtered quotient. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {P Q : F → Prop} {u r v s : F} {j h i t d k : ℕ}

theorem Rep.zero (a : Closed b P) : Rep b P j 0 h i 0 0 := by
  have e : Paid b P j 0 h i 0 := by
    refine ⟨.zero,?_⟩
    intro m l p
    have q := (fr_sub (phi_order b |>.sm (input b)) (phi_order b |>.sm (input b)) l)
    rw [sub_self,sub_self] at q
    exact a.eq a.zero q.symm
  exact e.zeroRep a

theorem Reps.base (x : Reps b P j h i t) (p : Table j h i t)
    (src : Basic b u) : ∃ r, Rep b P j 0 t (i-2) u r := by
  cases src with
  | u => exact ⟨_,x.u.weaken p.le (by omega)⟩
  | z => exact ⟨_,x.z.weaken p.le (by omega)⟩
  | v => exact ⟨_,x.v.weaken le_rfl (by omega)⟩
  | w => exact ⟨_,x.w⟩

theorem Reps.lin (x : Reps b P j h i t) (p : Table j h i t) (a : Closed b P)
    (l : Lin b 10 0 u) : ∃ r, Rep b P j 0 t (i-2) u r := by
  generalize e : 0 = d at l
  induction l with
  | var s => exact x.base p s
  | zero => rw [← e]; exact ⟨_,Rep.zero a⟩
  | dir | raise => omega
  | add _ _ m n =>
    obtain ⟨_,s⟩ := m e
    obtain ⟨_,v⟩ := n e
    exact ⟨_,s.add a v⟩
  | sub _ _ m n =>
    obtain ⟨_,s⟩ := m e
    obtain ⟨_,v⟩ := n e
    exact ⟨_,s.sub a v⟩
  | mul _ g m =>
    obtain ⟨_,s⟩ := m e
    exact ⟨_,s.mul a g⟩
  | eq _ g m =>
    obtain ⟨_,s⟩ := m e
    exact ⟨_,s.eq a g⟩

theorem Levels.kill {f : C} (g : Levels b P Q) (p : Rep b P j d h i u r)
    (q : Q r) (s : Natural b 10 f) (z : Vanishes b f) :
    Rep b P j d h i (fixed f*u) 0 := by
  apply (p.mul g.small s).change g.small
  rw [sub_zero]
  exact g.drop q (s.up (by decide)) z

theorem Sixth.discard (g : Sixth b) (q : Levels b P Q) (p : Table j h i t)
    (x : Reps b P j h i t) (r : Q (U b j))
    (m : k+2 ≤ t) (n : d+2 ≤ i-2) :
    ∃ f, Rep b P j 2 k d f 0 ∧ Lin b 10 1 (main6 b - f) := by
  obtain ⟨f,a,e,w,hf,sa,se,sw,za,ze,zw,eq⟩ := g
  obtain ⟨_,h⟩ := x.lin p q.small hf
  have r₀ := (h.weaken m n).lapZ q.small
  have u := (x.u.weaken (m.trans p.le) (n.trans (Nat.sub_le i 2))).normal q.small
  have z := (x.z.weaken (m.trans p.le) (n.trans (show i-2 ≤ i-1 by omega))).normal q.small
  have r₁ := q.kill (u.normal q.small) r sa za
  have r₂ := q.kill (u.side q.small) (q.large.mul r Natural.i) se ze
  have r₃ := q.kill (z.normal q.small) (q.large.mul r
    (Natural.i.mul (((nc b).inv (c_unit b)).up (by decide)))) sw zw
  refine ⟨_,?_,eq⟩
  simpa only [add_zero,xx,yy] using ((r₀.add q.small r₁).add q.small r₂).add q.small r₃

end
end QS.CoreZero.Elim
