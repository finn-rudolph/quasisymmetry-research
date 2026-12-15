module

public import QS.Proofs.CoreZeroElimFrame
import QS.Proofs.AxialStrengthAxis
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

/-! The physical orthonormal plane on the whole curved tube. The calculations specialize CoreZeroFrame and CoreZeroMoving without an orbit selection. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {x : E3}

def Plane (b : Background) (x : E3) :=
  x ∈ b.region ∧ fieldCurvature b.B x ≠ 0

theorem plane (b : Background) : ∀ᶠ x in 𝓝ˢ b.Γ, Plane b x := by
  have h : Setting b.region b.B b.K b.p := setting_of_coreData b.fill b.core
  apply eventually_nhdsSet_iff_forall.mpr
  intro x hx
  have s : Sm b (fieldCurvature b.B) := (rotT b).sm.dir (rotT b).sm
  filter_upwards [h.isOpen.mem_nhds (core_subset_positive b.fill b.core hx),
    (core s hx).continuousAt.eventually_ne (norm_pos_iff.mp (b.core.curvature_pos x hx))] with y hy ky using ⟨hy,ky⟩

theorem smoothΨ (b : Background) : Sm b b.Ψ :=
  domain b.fill.equilibrium.isOpen b.fill.axis.1 b.core.extended.primitive.smooth

theorem speed_sm (b : Background) : Sm b (speed b) :=
  ((smoothB b).and (plane b)).mono fun _ h => h.1.norm ℝ (b.fill.equilibrium.nonzero _ h.2.1.1)

theorem speed_ne (h : Plane b x) : speed b x ≠ 0 :=
  norm_ne_zero_iff.mpr (b.fill.equilibrium.nonzero _ h.1.1)

theorem invSpeed (b : Background) : Sm b (speed b)⁻¹ :=
  ((speed_sm b).and (plane b)).mono fun _ h => h.1.inv (speed_ne h.2)

def q (b : Background) := dot b.K (T b) * (speed b)⁻¹

theorem q_sm (b : Background) : Sm b (q b) :=
  ((smoothK b).dot (rotT b).sm).rmul (invSpeed b)

namespace Plane

theorem speedT (h : Plane b x) : speed b x • T b x = b.B x :=
  smul_inv_smul₀ (speed_ne h) _

theorem TT (h : Plane b x) : inner ℝ (T b x) (T b x) = 1 := by
  rw [real_inner_self_eq_norm_sq,T,fieldTangent,norm_smul,norm_inv,
    Real.norm_of_nonneg (norm_nonneg _),inv_mul_cancel₀ (show ‖b.B x‖ ≠ 0 from speed_ne h),one_pow]

theorem NN (h : Plane b x) : inner ℝ (N b x) (N b x) = 1 := by
  rw [real_inner_self_eq_norm_sq,N,normal,norm_smul,norm_inv,
    Real.norm_of_nonneg (norm_nonneg _),inv_mul_cancel₀ (norm_ne_zero_iff.mpr h.2),one_pow]

theorem NB (h : Plane b x) : inner ℝ (N b x) (b.B x) = 0 := by
  have k : Setting b.region b.B b.K b.p := setting_of_coreData b.fill b.core
  rw [N,normal,real_inner_smul_left,Axial.inner_fieldCurvature_field (k.dB h.1)
    (b.fill.equilibrium.nonzero _ h.1.1),mul_zero]

theorem NT (h : Plane b x) : inner ℝ (N b x) (T b x) = 0 := by
  rw [T,fieldTangent,real_inner_smul_right,h.NB,mul_zero]

theorem LB (h : Plane b x) : inner ℝ (L b x) (b.B x) = 0 := by
  rw [← h.speedT,real_inner_smul_right,show inner ℝ (L b x) (T b x) = 0 from
    inner_cross_self_left _ _,mul_zero]

theorem LT (h : Plane b x) : cross (L b x) (T b x) = N b x := by
  change cross (cross (T b x) (N b x)) _ = _
  rw [cross_cross_eq_left,h.TT,h.NT,one_smul,zero_smul,sub_zero]

theorem NL (h : Plane b x) : cross (N b x) (L b x) = T b x := by
  change cross _ (cross (T b x) (N b x)) = _
  rw [cross_cross_eq,h.NN,h.NT,one_smul,zero_smul,sub_zero]

theorem LL (h : Plane b x) : inner ℝ (L b x) (L b x) = 1 := by
  change inner ℝ (cross (T b x) (N b x)) (L b x) = _
  rw [inner_cross_eq,h.NL,h.TT]

theorem eN (h : Plane b x) : ep b x (normal b.B x) = 1 := by
  change (↑(inner ℝ (N b x) (N b x)) : ℂ) + Complex.I * ↑(inner ℝ (L b x) (N b x)) = 1
  rw [h.NN,show inner ℝ (L b x) (N b x) = 0 from inner_cross_self_right _ _]
  simp

theorem eL (h : Plane b x) : ep b x (binormal b.B x) = Complex.I := by
  change (↑(inner ℝ (N b x) (L b x)) : ℂ) + Complex.I * ↑(inner ℝ (L b x) (L b x)) = _
  rw [h.LL,real_inner_comm _ (N b x),
    show inner ℝ (L b x) (N b x) = 0 from inner_cross_self_right _ _]
  simp

theorem resolve (h : Plane b x) (w : E3) :
    w = inner ℝ w (T b x) • T b x + inner ℝ w (N b x) • N b x + inner ℝ w (L b x) • L b x := by
  have a : cross (T b x) (L b x) = -N b x := by rw [cross_swap,h.LT]
  have k : cross w (L b x) = inner ℝ w (N b x) • T b x - inner ℝ w (T b x) • N b x :=
    cross_cross_eq _ _ _
  have s := cross_cross_eq_left w (L b x) (L b x)
  rw [k,cross_sub_left',cross_smul_left',cross_smul_left',a,h.NL,h.LL,one_smul] at s
  rw [← sub_eq_zero]
  calc
    _ = inner ℝ w (N b x) • -N b x - inner ℝ w (T b x) • T b x -
        (inner ℝ w (L b x) • L b x - w) := by module
    _ = 0 := by rw [s,sub_self]

theorem split (h : Plane b x) :
    b.K x = q b x • b.B x + dot b.K (N b) x • N b x + dot b.K (L b) x • L b x := by
  refine (h.resolve _).trans ?_
  rw [← h.speedT,q,Pi.mul_apply,Pi.inv_apply,smul_smul,mul_assoc,inv_mul_cancel₀ (speed_ne h),mul_one]
  rfl

theorem q_ne (h : Plane b x) : q b x ≠ 0 := by
  apply mul_ne_zero _ (inv_ne_zero (speed_ne h))
  have e : inner ℝ (b.B x) (b.K x) ≠ 0 := ne_of_gt h.1.2
  rw [← h.speedT,real_inner_smul_left,real_inner_comm] at e
  exact right_ne_zero_of_mul e

theorem prim (h : Plane b x) (w : E3) :
    fderiv ℝ b.Ψ x w = speed b x * inner ℝ (b.K x) (cross w (T b x)) := by
  rw [fderiv_eq_inner_gradient,b.core.extended.primitive.gradient_eq x h.1.1,
    inner_cross_eq,real_inner_comm (cross (b.K x) w),inner_cross_eq,
    ← h.speedT,cross_smul_right',real_inner_smul_right]

theorem tiltN (h : Plane b x) :
    dot b.K (N b) x = (speed b x)⁻¹ * D (L b) b.Ψ x := by
  rw [D,h.prim,h.LT,inv_mul_cancel_left₀ (speed_ne h)]
  rfl

theorem tiltL (h : Plane b x) :
    dot b.K (L b) x = -(speed b x)⁻¹ * D (N b) b.Ψ x := by
  rw [D,h.prim,cross_swap,inner_neg_right,mul_neg,neg_mul_neg,inv_mul_cancel_left₀ (speed_ne h)]
  rfl

end Plane

end
end QS.CoreZero.Elim
