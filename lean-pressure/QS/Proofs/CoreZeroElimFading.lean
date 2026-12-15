module

public import QS.Proofs.CoreZeroElimLapOrder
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

/-! Only the phi term in the acceleration may have a coefficient nonzero at the core. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {W : Set E3} {a : C} {u v : F}

/-- Terms for which the Laplacian's magnetic derivative is admissible
in the seventh equation. -/
structure Admissible (b : Background) (u : F) : Prop where
  lin : Lin b 4 0 u
  rate : Weak b (dd b (lap b u))

theorem Admissible.eq (p : Admissible b u) (h : Same b u v) : Admissible b v := by
  have e : Same b (lap b u) (lap b v) := ((h.dir _).dir _).add ((h.dir _).dir _)
  exact ⟨p.lin.eq h,p.rate.eq (e.dir _)⟩

theorem Admissible.add (p : Admissible b u) (q : Admissible b v) : Admissible b (u+v) := by
  have a := (p.lin.lap (by decide)).sm
  have d := (q.lin.lap (by decide)).sm
  exact ⟨p.lin.add q.lin,(p.rate.magSum q.rate a d).eq ((lap_add p.lin.sm q.lin.sm).dir _).symm⟩

theorem Admissible.fade (s : Natural b 4 a) (z : Vanishes b a)
    (p : Lin b 4 0 u) : Admissible b (fixed a*u) := by
  have m := p.mul s
  have e := (lap_prod p s (by decide)).up (by decide : 6 ≤ 7)
  have h := (p.lap (by decide)).mul s
  refine ⟨m,Weak.recover e (m.lap (by decide)).sm h.sm ?_⟩
  exact Weak.vanish ((p.lap (by decide)).up (by decide)) (p.lapDorder.up (by decide))
    (s.up (by decide)) z

theorem Admissible.phiTerm (s : Natural b 4 a) : Admissible b (fixed a*phi b) := by
  refine ⟨(Lin.var .u).mul s,Weak.low_rate ?_⟩
  exact ((lap_prod (.var .u) s (by decide)).pull
    (((lapU b).up (by decide)).mul (s.up (by decide)))).up (by decide)

theorem VanBlock.off (p : VanBlock b) : Vanishes b (off₁ b) := by
  intro x h
  have e : inner ℝ (grad b x) (b.K x) = 0 := by
    rw [core_parallel h,real_inner_smul_right,gradB h,mul_zero]
  have m : inner ℝ (grad b x) (D (N b) b.B x) = 0 := by
    rw [gradN h,real_inner_smul_left,p.alongN.n x h,mul_zero]
  have t : inner ℝ (D b.B (grad b) x) (N b x) = 0 := by
    apply mul_left_cancel₀ (core (plane b) h).q_ne
    rw [← real_inner_smul_left,(rotGrad b).spin (by decide) h,gradN h,map_smul,
      real_inner_smul_left,real_inner_comm (N b x) (spinMap b x (N b x)),no_self,mul_zero,mul_zero]
  simp only [off₁,shift,proj,stretchB,liftR,dot,Pi.add_apply,Pi.sub_apply,Pi.mul_apply,
    e,m,t,gradB h,Complex.ofReal_zero,zero_mul,zero_add,sub_zero]

theorem VanBlock.flowN (p : VanBlock b) :
    Vanishes b (flow b (N b) (N b)) ∧ Vanishes b (flow b (N b) (L b)) := by
  constructor
  · intro x h
    simp only [flow,stretchB,proj,liftR,dot,Pi.sub_apply,
      real_inner_comm (N b x) (D b.B (N b) x),(core (ortho b) h).n,p.alongN.n x h,
      sub_self]
  intro x h
  have m := (core (ortho b) h).skewNL
  rw [zeroNL h,zero_add] at m
  simp only [flow,stretchB,proj,liftR,dot,Pi.sub_apply,
    real_inner_comm (L b x) (D b.B (N b) x),m,p.alongL.n x h,sub_self]

end
end QS.CoreZero.Elim
