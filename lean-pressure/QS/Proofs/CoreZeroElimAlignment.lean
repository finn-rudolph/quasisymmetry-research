module

public import QS.Proofs.CoreZeroElimHessian
public import QS.Proofs.CoreZeroElimNormal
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

/-! Core values of the principal coefficients, including the transverse bracket and the two missing columns. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {W : Set E3} {x : E3}

def twist (b : Background) := CoreZero.bracket (L b) (N b)

theorem rotTwist (b : Background) : Rot b 3 (twist b) :=
  (rotL b).comm (rotN b) (by decide)

theorem VanBlock.twist_ax (s : VanBlock b) (hw : b.Ready W) :
    Vanishes b (ax b (twist b)) ∧ Vanishes b (ay b (twist b)) := by
  have n := (rotN b).sm
  have l := (rotL b).sm
  constructor
  · intro x h
    have m := self_dir n ((plane b).mono fun _ p => p.NN) (L b) h
    simp only [ax,proj,liftR,dot,twist,CoreZero.bracket,Pi.sub_apply,inner_sub_right,
      m,s.alongN.turn hw h,sub_zero,Complex.ofReal_zero]
  intro x h
  have m := self_dir l ((plane b).mono fun _ p => p.LL) (N b) h
  have p := core (dot_const n l 0 ((plane b).mono fun _ _ => (real_inner_comm _ _).trans
    (inner_cross_self_right _ _)) (L b)) h
  rw [s.alongL.turn hw h,zero_add] at p
  simp only [ay,proj,liftR,dot,twist,CoreZero.bracket,Pi.sub_apply,inner_sub_right,
    m,p,sub_zero,Complex.ofReal_zero]

theorem VanBlock.dcN (s : VanBlock b) (hw : b.Ready W) (h : x ∈ b.Γ) :
    D (N b) (c b) x = 3 * pivot b x := by
  rw [s.alongN.dc hw h]
  simp only [tiltRatio,pivot,c,sq,dot,liftR,Pi.mul_apply,Pi.inv_apply,Complex.ofReal_mul,
    Complex.ofReal_inv]
  push_cast
  ring

theorem VanBlock.dcL (s : VanBlock b) (hw : b.Ready W) : Vanishes b (D (L b) (c b)) := by
  intro x h
  rw [s.alongL.dc hw h,tiltRatio,(core (plane b) h).gradL,zero_mul,mul_zero,
    Complex.ofReal_zero,zero_mul]

theorem timeN (hw : b.Ready W) (h : x ∈ b.Γ) :
    atime b (jx b) x = -2 * (c b x * (sq b x)⁻¹) := by
  have t := (core (ortho b) h).bn
  rw [real_inner_comm (grad b x)] at t
  simp only [atime,jx,CoreZero.bracket,Pi.sub_apply,Pi.mul_apply,Pi.inv_apply,c,
    proj,liftR,dot,inner_sub_right,pressure_core hw h,eq_neg_of_add_eq_zero_left t]
  push_cast
  ring

theorem timeL (hw : b.Ready W) : Vanishes b (atime b (jy b)) := by
  intro x h
  have t := (core (ortho b) h).bl
  rw [real_inner_comm (grad b x)] at t
  simp only [atime,jy,CoreZero.bracket,Pi.sub_apply,Pi.mul_apply,Pi.inv_apply,
    proj,liftR,dot,inner_sub_right,pressure_core hw h,eq_neg_of_add_eq_zero_left t,
    (core (plane b) h).gradL,neg_zero,sub_zero,Complex.ofReal_zero,mul_zero]

theorem zeroP₂ (hw : b.Ready W) : Vanishes b (p₂ b) := by
  intro x h
  simp only [p₂,stretchB,proj,liftR,dot,Pi.mul_apply,pressure_core hw h,(core (plane b) h).gradL,
    Complex.ofReal_zero,mul_zero]

theorem zeroSz (hw : b.Ready W) : Vanishes b (sz b) := (zeroP₂ hw).mul _

theorem VanBlock.zeroOff (s : VanBlock b) : Vanishes b (off₂ b) := by
  intro x h
  have t := core (dot_const (rotGrad b).sm (rotL b).sm 0
    ((plane b).mono fun _ p => p.gradL) b.B) h
  have v : inner ℝ (grad b x) (D b.B (L b) x) = 0 := by
    rw [gradN h,real_inner_smul_left,zeroNL h,mul_zero]
  have w : inner ℝ (grad b x) (D (L b) b.B x) = 0 := by
    rw [gradN h,real_inner_smul_left,s.alongL.n _ h,mul_zero]
  rw [v,zero_add] at t
  simp only [off₂,shift,proj,stretchB,Pi.add_apply,Pi.mul_apply,liftR,dot,w,gradB h,
    real_inner_comm (L b x) (D b.B (grad b) x),t,Complex.ofReal_zero,zero_mul,zero_add]

end
end QS.CoreZero.Elim
