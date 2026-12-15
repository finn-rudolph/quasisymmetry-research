module

public import QS.Proofs.CoreZeroElimPressure
public import QS.Proofs.CoreZeroElimDrift
public import QS.Proofs.CoreZeroElimTrace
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
import Mathlib.Tactic.Abel

/-! Calculus of linear expressions and commutators, retaining the background jet bounds. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {u v w : F} {a : C} {X Y : VF} {k n : ℕ}

theorem Same.shift (s : Same b u v) (e : w = u) : Same b w v := e.symm ▸ s

theorem Same.neg (s : Same b u v) : Same b (-u) (-v) :=
  s.mono fun _ h z => congrArg Neg.neg (h z)

theorem act_add (s : Smooth b u) (t : Smooth b v) (X : VF) :
    Same b (act X (u+v)) (act X u + act X v) := by
  filter_upwards [s,t] with x p q z
  simp only [act,D,Pi.add_apply,fderiv_add ((p z).differentiableAt (by simp))
    ((q z).differentiableAt (by simp)),add_apply]

theorem act_const (s : Smooth b u) (a : ℂ) (X : VF) :
    Same b (act X (fixed (fun _ => a)*u)) (fixed (fun _ => a)*act X u) := by
  apply (act_mul (Sm.cnst a) s X).eq
  have p : D X (fun _ => a) = 0 := by funext x; simp [D]
  rw [p,show fixed (0:C) = 0 from rfl,zero_mul,add_zero]

theorem act_comm (s : Smooth b u) (p : Sm b X) (q : Sm b Y) :
    Same b (act X (act Y u) - act Y (act X u)) (act (CoreZero.bracket X Y) u) := by
  filter_upwards [s,p,q] with x t r j z
  exact commute r j (t z)

theorem act_swap (s : Smooth b u) (p : Sm b X) (q : Sm b Y) :
    Same b (act X (act Y u)) (act Y (act X u) + act (CoreZero.bracket X Y) u) :=
  (act_comm s p q).mono fun _ h z => sub_eq_iff_eq_add'.mp (h z)

theorem Rot.sub (s : Rot b k X) (t : Rot b k Y) : Rot b k (X-Y) := by
  refine ⟨s.sm.sub t.sm,(s.rate.sub t.rate).eq ?_⟩
  filter_upwards [s.sm,t.sm] with x sx tx z
  simp only [turned,D,Function.comp_apply,Pi.sub_apply,map_sub,
    fderiv_sub (sx.differentiableAt (by simp)) (tx.differentiableAt (by simp)),sub_apply]
  abel

theorem Rot.comm (s : Rot b k X) (t : Rot b k Y) (e : 1 ≤ k) :
    Rot b (k+1) (CoreZero.bracket X Y) := (s.dir t e).sub (t.dir s e)

theorem Lin.shift (p : Lin b k n u) (e : u = v) : Lin b k n v := e ▸ p

theorem Lin.scale (p : Lin b k n u) (d : ℂ) : Lin b k n (fixed (fun _ => d)*u) :=
  p.mul (Natural.const _)

theorem Lin.halve (s : Lin b k n (twice u)) : Lin b k n u := by
  apply (s.scale (2:ℂ)⁻¹).eq
  exact Eventually.of_forall fun x z => by
    simp only [twice,fixed,Pi.mul_apply,Pi.add_apply]
    ring

theorem Lin.xx (p : Lin b k n u) (e : 2 ≤ k) : Lin b k (n+1) (xx b u) :=
  p.dir ((rotN b).up e)
theorem Lin.yy (p : Lin b k n u) (e : 2 ≤ k) : Lin b k (n+1) (yy b u) :=
  p.dir ((rotL b).up e)
theorem Lin.dd (p : Lin b k n u) (e : 1 ≤ k) : Lin b k (n+1) (dd b u) :=
  p.dir ((rotB b).up e)

theorem Lin.twice (p : Lin b k n u) : Lin b k n (twice u) := p.add p
theorem Lin.four (p : Lin b k n u) : Lin b k n (four u) := p.twice.twice
theorem Lin.six (p : Lin b k n u) : Lin b k n (six u) := ((p.add p).add p).twice

end
end QS.CoreZero.Elim
