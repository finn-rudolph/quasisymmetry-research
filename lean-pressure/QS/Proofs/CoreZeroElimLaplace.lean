module

public import QS.Proofs.CoreZeroElimCalculus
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
import Mathlib.Tactic.LinearCombination

/-! Derive the first transverse Laplacian bound from divergence before using the coefficient-sensitive version. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

def lap (b : Background) (u : F) := xx b (xx b u) + yy b (yy b u)

variable {b : Background} {u : F} {k d : ℕ}

theorem Lin.lap (p : Lin b k d u) (e : 2 ≤ k) : Lin b k (d+2) (lap b u) :=
  ((p.xx e).xx e).add ((p.yy e).yy e)

theorem Lin.zeta (p : Lin b k d u) (e : 2 ≤ k) : Lin b k (d+1) (op (zo b) u) := by
  rw [op_z,op_y]
  exact ((p.xx e).add ((p.yy e).scale (-Complex.I))).scale _

theorem Lin.lapZ (p : Lin b k d u) (e : 2 ≤ k) : Lin b k (d+2) (lapZ b u) := by
  have q : Lin b k (d+1) (op (yo b) u) := by rw [op_y]; exact (p.yy e).scale (-Complex.I)
  exact ((p.zeta e).zeta e).sub (q.zeta e)

theorem act_zeta (p : Smooth b u) (A : VF) :
    Same b (act A (op (zo b) u))
      (fixed (fun _ => (2:ℂ)⁻¹)*(act A (xx b u) + fixed (-ii)*act A (yy b u))) := by
  have x := p.dir (rotN b).sm
  have y := p.dir (rotL b).sm
  have v := y.mul (Sm.cnst (-Complex.I))
  rw [op_z,op_y]
  exact (act_const (x.add v) _ A).trans
    (((act_add x v A).trans ((Same.refl _).add (act_const y (-Complex.I) A))).mul _)

theorem lap_eq (p : Smooth b u) :
    Same b (four (lapZ b u)) (lap b u + fixed ii*act (CoreZero.bracket (N b) (L b)) u) := by
  have s := (act_comm p (rotN b).sm (rotL b).sm).symm
  have y := p.dir (rotL b).sm
  apply Same.trans _ ((Same.refl _).add (s.mul _)).symm
  have v (Y : VF) : Same b (act Y (op (yo b) u)) (fixed (-ii)*act Y (yy b u)) := by
    rw [op_y]; exact act_const y (-Complex.I) Y
  filter_upwards [act_zeta p (N b),act_zeta p (L b),v (N b),v (L b)] with x hx hy vx vy z
  simp only [four,twice,lapZ,lap,Pi.sub_apply,Pi.add_apply]
  rw [op_z,op_z b (op (yo b) u)]
  simp only [op_y] at vx vy
  simp only [show ∀ a, op (yo b) a = fixed (-ii)*act (L b) a from op_y b,Pi.mul_apply,
    Pi.add_apply,hx z,hy z]
  simp only [Pi.mul_apply,Pi.add_apply,vx z,vy z,xx,yy,fixed,Pi.neg_apply,ii,Pi.sub_apply]
  linear_combination -(act (L b) (act (L b) u) z x) * Complex.I_sq

theorem lap_err (p : Lin b k 0 u) (e : 3 ≤ k) :
    Lin b k 1 (four (lapZ b u) - lap b u) := by
  have s := (p.dir (((rotN b).comm (rotL b) (by decide)).up e)).scale Complex.I
  apply s.eq
  filter_upwards [lap_eq p.sm] with x hx z
  simp only [Pi.sub_apply,hx z,Pi.add_apply,add_sub_cancel_left]
  rfl

theorem lapU (b : Background) : Lin b 3 1 (lap b (phi b)) := by
  have p := (magV b).xx (by decide)
  have q := (magW b).yy (by decide)
  have r := (lin_divV b).dd (by decide)
  have n := rotN b
  have l := rotL b
  have m := (rotB b).up (by decide : 1 ≤ 2)
  have e := ((projected_order b).sm (input b))
  have f := ((eta_order b).sm (input b))
  have s := ((phi_order b).sm (input b))
  have h := (Lin.var .v).dir (m.comm n (by decide))
  have k := (Lin.var .w).dir (m.comm l (by decide))
  apply ((((p.add q).sub r).add h).add k).eq
  filter_upwards [act_add (e.dir m.sm) (s.dir n.sm) (N b),
    act_add (f.dir m.sm) (s.dir l.sm) (L b),act_add (e.dir n.sm) (f.dir l.sm) b.B,
    act_comm e m.sm n.sm,act_comm f m.sm l.sm] with x a d g j o z
  simp only [lap,xx,yy,dd,Pi.add_apply,Pi.sub_apply,a z,d z,g z,← j z,← o z]
  ring

theorem lapZU (b : Background) : Lin b 3 1 (lapZ b (phi b)) := by
  have e := (lap_err (Lin.var (b := b) .u) (by decide : 3 ≤ 3)).add (lapU b)
  rw [sub_add_cancel] at e
  exact e.halve.halve

end
end QS.CoreZero.Elim
