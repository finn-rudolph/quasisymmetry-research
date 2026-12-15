module

public import QS.Proofs.CoreZeroElimStationary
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

/-! Differentiate the commuting-fields identity at the core. The longitudinal components have opposite signs for the field and generator. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {W : Set E3} {x : E3} {X : VF}

theorem d2K (h : x ∈ b.Γ) : fderiv ℝ (fderiv ℝ b.K) x = 0 := by
  let R := rotationField b.o b.e
  have e : fderiv ℝ (b.K-R) =ᶠ[𝓝 x] fun y => fderiv ℝ b.K y - fderiv ℝ R x := by
    filter_upwards [((smoothK b).filter_mono (nhds_le_nhdsSet h))] with y hy
    have m : DifferentiableAt ℝ b.K y := hy.differentiableAt (by simp)
    have n : DifferentiableAt ℝ R y := differentiableAt_rot _ _ y
    rw [fderiv_sub m n]
    have u : fderiv ℝ R y = fderiv ℝ R x := by
      ext1 w
      unfold R
      rw [fderiv_rot_apply,fderiv_rot_apply]
    rw [u]
  have k := congrArg norm (b.flat x h (1+1))
  rw [← norm_iteratedFDeriv_fderiv,norm_iteratedFDeriv_one,norm_zero,norm_eq_zero] at k
  change fderiv ℝ (fderiv ℝ (b.K-R)) x = 0 at k
  rw [e.fderiv_eq,fderiv_sub_const] at k
  exact k

theorem Along.hessian (p : Along b X) (hw : b.Ready W) (h : x ∈ b.Γ) :
    D X (grad b) x = (3 * tiltRatio b X x) • grad b x := by
  have a := core (smoothB b) h
  have k := core (smoothK b) h
  have e : D b.K b.B =ᶠ[𝓝 x] D b.B b.K :=
    ((plane b).filter_mono (nhds_le_nhdsSet h)).mono fun _ s =>
      ((setting b).fderiv_generator_field s.1).symm
  have t : D X (D b.K b.B) x = D X (D b.B b.K) x :=
    DFunLike.congr_fun (show fderiv ℝ _ x = fderiv ℝ _ x from e.fderiv_eq) _
  rw [d_d X k a,d_d X a k,d2K h,zero_apply,zero_apply,zero_add,
    core_parallel h,map_smul] at t
  have u : D (D X b.K) b.B x = (-q b x * tiltRatio b X x) • grad b x := by
    rw [D,p.gen h,map_smul]
    rfl
  have v : D (D X b.B) b.K x = tiltRatio b X x • q b x • grad b x := by
    rw [D,p.field hw h,map_smul,← dBK h]
    rfl
  have w : D (D X b.B) b.B x = tiltRatio b X x • grad b x := by
    rw [D,p.field hw h,map_smul]
    rfl
  rw [u,v] at t
  rw [grad,d_d X a a,w]
  apply smul_right_injective E3 (core (plane b) h).q_ne
  dsimp only
  rw [smul_add,eq_sub_of_add_eq t]
  unfold grad
  module

theorem self_dir (p : Sm b X) (s : ∀ᶠ y in 𝓝ˢ b.Γ, dot X X y = 1)
    (Y : VF) (h : x ∈ b.Γ) : inner ℝ (X x) (D Y X x) = 0 := by
  have f := core (dot_const p p 1 s Y) h
  linarith only [f]

theorem Along.dc (s : Along b X) (hw : b.Ready W) (h : x ∈ b.Γ) :
    D X (c b) x = ↑(3 * tiltRatio b X x) * c b x := by
  have a := (rotGrad b).sm
  have n := (rotN b).sm
  have k : inner ℝ (grad b x) (D X (N b) x) = 0 := by
    rw [gradN h,real_inner_smul_left,self_dir n ((plane b).mono fun _ p => p.NN) X h,mul_zero]
  rw [c,D,dir_lift ((core (a.dot n) h).differentiableAt (by simp))]
  unfold dot
  rw [fderiv_inner_apply ℝ ((core a h).differentiableAt (by simp))
    ((core n h).differentiableAt (by simp))]
  change (↑(inner ℝ (grad b x) (D X (N b) x) + inner ℝ (D X (grad b) x) (N b x)) : ℂ) = _
  rw [k,zero_add,s.hessian hw h,real_inner_smul_left,Complex.ofReal_mul]
  rfl

theorem Along.turn (s : Along b X) (hw : b.Ready W) (h : x ∈ b.Γ) :
    inner ℝ (N b x) (D X (L b) x) = 0 := by
  have t := core (dot_const (rotGrad b).sm (rotL b).sm 0
    ((plane b).mono fun _ p => p.gradL) X) h
  rw [s.hessian hw h,real_inner_smul_right,real_inner_comm (grad b x),
    (core (plane b) h).gradL,mul_zero,add_zero,gradN h,real_inner_smul_left] at t
  exact (mul_eq_zero.mp t).resolve_left (Complex.ofReal_ne_zero.mp (c_unit b x h))

end
end QS.CoreZero.Elim
