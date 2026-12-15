module

public import QS.Proofs.CoreZeroElimSeven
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

/-! The diagonal fit axis is orthogonal to the core tangent. Thus the entire transverse magnetic block vanishes there. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {W : Set E3} {f : RF} {x : E3}

theorem Tiny.zero (p : Tiny b f) (h : x ∈ b.Γ) : f x = 0 := by
  obtain ⟨M,_,q⟩ := p
  have m : ‖f x‖ ≤ M * size b.Ψ x := core q h x
  rw [b.flat_size x h,mul_zero] at m
  exact norm_le_zero_iff.mp m

theorem core_parallel (h : x ∈ b.Γ) : b.K x = q b x • b.B x := by
  have r := (core (plane b) h).split
  rwa [(tiltN b).val.zero h,(tiltL b).val.zero h,zero_smul,zero_smul,add_zero,add_zero] at r

theorem spinNL (h : x ∈ b.Γ) : skewPart b (N b) (L b) x = 0 := by
  have r := core (plane b) h
  have d := (core (smoothK b) h).differentiableAt (by simp)
  have k := (fit_on_core b.circle b.flat d h).2.1
  have f : b.K x = cross b.e (x - b.o) :=
    sub_eq_zero.mp (DFunLike.congr_fun (b.flat _ h 0) 0)
  have u := inner_cross_self_left b.e (x - b.o)
  rw [← f,core_parallel h,real_inner_smul_left] at u
  have y := (mul_eq_zero.mp u).resolve_left r.q_ne
  rw [skewPart,spin_eq,k,real_inner_comm,inner_cross_eq,cross_swap _ (N b x),r.NL,
    inner_neg_right,real_inner_comm,T,fieldTangent,real_inner_smul_left,y,mul_zero,neg_zero]

theorem vanBlock (hw : b.Ready W) (hs : b.SmallFit W) : VanBlock b := by
  have n {X} (p : Sm b X) :=
    small_entry hw hs (rotN b).sm p ((plane b).mono fun _ h => h.NB) (tiltN b)
  have l {X} (p : Sm b X) :=
    small_entry hw hs (rotL b).sm p ((plane b).mono fun _ h => h.LB) (tiltL b)
  have f {X Y : VF} (p : Tiny b (q b * dot X (D Y b.B) - skewPart b X Y))
      (t : ∀ x ∈ b.Γ, skewPart b X Y x = 0) : Vanishes b (liftR (dot X (D Y b.B))) := by
    intro x hx
    have e := p.zero hx
    rw [Pi.sub_apply,t _ hx,sub_zero,Pi.mul_apply] at e
    exact Complex.ofReal_eq_zero.mpr ((mul_eq_zero.mp e).resolve_left (core (plane b) hx).q_ne)
  refine ⟨f (n (rotN b).sm) ?_,f (n (rotL b).sm) (fun _ => spinNL),
    f (l (rotN b).sm) ?_,f (l (rotL b).sm) ?_⟩
  · intro x _
    linarith only [skew_pair b (N b) (N b) x]
  · intro x hx
    rw [skew_pair,spinNL hx,neg_zero]
  intro x _
  linarith only [skew_pair b (L b) (L b) x]

end
end QS.CoreZero.Elim
