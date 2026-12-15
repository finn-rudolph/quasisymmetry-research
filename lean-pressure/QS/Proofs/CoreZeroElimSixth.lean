module

public import QS.Proofs.CoreZeroElimLaplacianProduct
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Row (52) by comparing the two calculations of the second magnetic derivative of the transverse Laplacian of phi. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {W : Set E3} {u v : F}

theorem sixth_identity (hw : b.Ready W) (s : VanBlock b) :
    Cut b (main6 b + lap b (accel b)) := by
  obtain ⟨a,g,p,q,t⟩ := lap_source b
  have r := from_div hw s p q t
  have d := double_comm s
  have e := lap_accel b
  have j := (lap_X hw s a g p q t).mul ((nc b).up (by decide))
  have f := (flux_main hw).four
  have c' := (cross_main hw s).twice
  apply (((((Cut.sub r d).sub e).add j).sub f).add c').shift
  unfold main6 four six twice thrice
  ring

theorem lap_minus (s : Smooth b u) :
    Same b (lap b (-u)) (-(lap b u)) := by
  have t : Smooth b (-u) := by
    filter_upwards [s] with x h z using (h z).neg
  have h (X : VF) : act X 0 = 0 := by funext z x; simp [act,D]
  have e : Same b (lap b 0) 0 := by
    simp only [lap,xx,yy,h,zero_add]
    exact Same.refl _
  have p := lap_add t s
  rw [neg_add_cancel] at p
  exact (p.symm.trans e).mono fun _ h z => eq_neg_of_add_eq_zero_left (h z)

theorem lap_four (s : Smooth b u) :
    Same b (lap b (four u)) (four (lap b u)) :=
  (lap_add (s.add s) (s.add s)).trans ((lap_add s s).add (lap_add s s))

theorem lapZ_neg (p : Lin b 4 0 u) :
    Lin b 4 1 (lapZ b (-(four u)) + lap b u) := by
  have h := lap_err p.four.neg (by decide)
  have e := (lap_minus p.four.sm).trans (lap_four p.sm).neg
  apply Lin.halve
  apply Lin.halve
  apply (h.eq ((Same.refl _).sub e)).shift
  unfold four twice
  ring

theorem sixth (hw : b.Ready W) (hs : b.SmallFit W) : Sixth b := by
  obtain ⟨a,d,g,x,y,z,l,m,n,e⟩ := sixth_identity hw (vanBlock hw hs)
  have s := accel_lin b
  refine ⟨_,_,_,_,s.four.neg.up (by decide),x.up (by decide),y.up (by decide),
    z.up (by decide),l,m,n,?_⟩
  apply ((Lin.up e (by decide : 7 ≤ 10)).sub ((lapZ_neg s).up (by decide))).shift
  unfold bin
  ring

end
end QS.CoreZero.Elim
