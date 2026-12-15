module

public import QS.Proofs.CoreZeroElimCore
import QS.Proofs.CoreVariation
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
import Mathlib.Tactic.Linarith

/-! Core jets, using the flat rotation and the pressure differential, independently of any departing sequence. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {W : Set E3} {x : E3} {X : VF}

theorem dp_zero (hw : b.Ready W) (h : x ∈ b.Γ) : fderiv ℝ b.p x = 0 := by
  obtain ⟨U,_,inc,_,C,_,e⟩ := hw.zero.estimates
  have m := (e x (inc h)).2
  rw [Metric.infDist_zero_of_mem h,zero_pow (by decide : 3 ≠ 0),mul_zero] at m
  have t : ‖fderiv ℝ b.p x‖ + ‖fderiv ℝ (angularPairing b.B b.K) x‖ ≤ 0 := by
    refine le_trans ?_ m
    apply le_trans _ (le_add_of_nonneg_right (norm_nonneg _))
    apply le_trans _ (le_add_of_nonneg_right (abs_nonneg _))
    apply le_trans _ (le_add_of_nonneg_right (abs_nonneg _))
    exact add_le_add (le_add_of_nonneg_left (norm_nonneg _)) le_rfl
  exact norm_le_zero_iff.mp ((le_add_of_nonneg_right (norm_nonneg _)).trans t)

theorem pressure_core (hw : b.Ready W) (h : x ∈ b.Γ) (X : VF) :
    inner ℝ (b.B x) (D X b.B x) = inner ℝ (grad b x) (X x) := by
  have s := core (plane b) h
  have t := (setting b).fderiv_H s.1 (X x)
  rw [dp_zero hw h,zero_apply,zero_add,fderiv_eq_inner_gradient] at t
  rw [grad,D,D,(setting b).field_accel s.1]
  exact t.symm

theorem gradB (h : x ∈ b.Γ) : inner ℝ (grad b x) (b.B x) = 0 := by
  have p := core (smoothB b) h
  have k := (nsq b).zeroD (by decide) x h
  have r := (core ((smoothB b).dot (smoothB b)) h).differentiableAt (by simp)
  rw [sq,D,dir_lift r,Complex.ofReal_eq_zero] at k
  unfold dot at k
  have d := p.differentiableAt (by simp)
  rw [fderiv_inner_apply ℝ d d,real_inner_comm (b.B x)] at k
  rw [real_inner_comm]
  unfold grad D
  linarith only [k]

theorem gradN (h : x ∈ b.Γ) :
    grad b x = inner ℝ (grad b x) (N b x) • N b x := by
  have r := core (plane b) h
  have s := r.expand (grad b x)
  rwa [gradB h,r.gradL,zero_mul,zero_smul,zero_smul,zero_add,add_zero] at s

theorem dK_spin (p : Sm b X) (h : x ∈ b.Γ) :
    D X b.K x = spinMap b x (X x) := by
  apply sub_eq_zero.mp
  ext i
  exact Complex.ofReal_eq_zero.mp (core_error (loss p i) (by decide) h)

theorem dBK (h : x ∈ b.Γ) : D b.B b.K x = q b x • grad b x :=
  (dK_spin (smoothB b) h).trans ((rotB b).spin (by decide) h).symm

/-- Both transverse columns of the velocity gradient vanish on the core.
The generator derivative is also longitudinal for these directions. -/
structure Along (b : Background) (X : VF) : Prop where
  sm : Sm b X
  n : ∀ x ∈ b.Γ, inner ℝ (N b x) (D X b.B x) = 0
  l : ∀ x ∈ b.Γ, inner ℝ (L b x) (D X b.B x) = 0
  kn : ∀ x ∈ b.Γ, inner ℝ (N b x) (spinMap b x (X x)) = 0
  kl : ∀ x ∈ b.Γ, inner ℝ (L b x) (spinMap b x (X x)) = 0

theorem no_self (b : Background) (X : VF) (x : E3) :
    inner ℝ (X x) (spinMap b x (X x)) = 0 := by
  rw [spin_eq,real_inner_comm]
  exact inner_cross_self_right _ _

theorem VanBlock.alongN (s : VanBlock b) : Along b (N b) := by
  refine ⟨(rotN b).sm,fun x h => Complex.ofReal_eq_zero.mp (s.a x h),
    fun x h => Complex.ofReal_eq_zero.mp (s.e x h),fun _ _ => no_self _ _ _,?_⟩
  intro x h
  change skewPart b (L b) (N b) x = 0
  rw [skew_pair,spinNL h,neg_zero]

theorem VanBlock.alongL (s : VanBlock b) : Along b (L b) :=
  ⟨(rotL b).sm,fun x h => Complex.ofReal_eq_zero.mp (s.d x h),
    fun x h => Complex.ofReal_eq_zero.mp (s.g x h),fun _ h => spinNL h,fun _ _ => no_self _ _ _⟩

def tiltRatio (b : Background) (X : VF) (x : E3) :=
  inner ℝ (grad b x) (X x) * (inner ℝ (b.B x) (b.B x))⁻¹

theorem Along.field (s : Along b X) (hw : b.Ready W) (h : x ∈ b.Γ) :
    D X b.B x = tiltRatio b X x • b.B x := by
  have p := (core (plane b) h).expand (D X b.B x)
  rw [real_inner_comm (N b x),real_inner_comm (L b x),s.n x h,s.l x h,zero_smul,
    zero_smul,add_zero,add_zero,real_inner_comm (b.B x),pressure_core hw h] at p
  exact p

theorem Along.gen (s : Along b X) (h : x ∈ b.Γ) :
    D X b.K x = (-q b x * tiltRatio b X x) • b.B x := by
  have m := (core (plane b) h).expand (spinMap b x (X x))
  rw [real_inner_comm (N b x),real_inner_comm (L b x),s.kn x h,s.kl x h,zero_smul,
    zero_smul,add_zero,add_zero,skew,← dK_spin (smoothB b) h,dBK h,real_inner_smul_right,
    real_inner_comm (grad b x)] at m
  rw [dK_spin s.sm h,m,tiltRatio]
  congr 1
  ring

end
end QS.CoreZero.Elim
