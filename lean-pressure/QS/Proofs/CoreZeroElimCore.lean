module

public import QS.Proofs.CoreZeroElimBlock
public import QS.Proofs.CoreZeroElimAxes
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

/-! Every natural coefficient has zero magnetic derivative on the core by exact agreement of all fitted jets there. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {k : ℕ} {u : F} {a : C} {X : VF} {x : E3}

theorem core_error (p : Error b k u) (e : k ≤ 13) (h : x ∈ b.Γ) : u x x = 0 := by
  obtain ⟨_,_,q⟩ := p.errors e
  obtain ⟨_,ax,o⟩ := fit_on_core b.circle b.flat
    ((core (smoothK b) h).differentiableAt (by simp)) h
  have t : budget b x x = 0 := by simp [budget,fit,o,ax,b.flat x h]
  have d := core q h x
  rw [t,mul_zero] at d
  exact norm_le_zero_iff.mp d

theorem Natural.zeroD (p : Natural b k a) (e : k ≤ 13) : Vanishes b (D b.B a) := by
  intro x hx
  have f : fderiv ℝ a x (b.K x) = 0 := core_error p.rate e hx
  rw [core_parallel hx,map_smul] at f
  exact (smul_eq_zero.mp f).resolve_left (core (plane b) hx).q_ne

theorem Rot.spin (p : Rot b k X) (e : k ≤ 13) (h : x ∈ b.Γ) :
    q b x • D b.B X x = spinMap b x (X x) := by
  have w : turned b X x x = 0 := by
    ext i
    exact Complex.ofReal_eq_zero.mp (core_error (p.rate i) e h)
  change fderiv ℝ X x (b.K x) - spinMap b x (X x) = 0 at w
  rw [core_parallel h,map_smul,sub_eq_zero] at w
  exact w

theorem zeroNL (h : x ∈ b.Γ) : inner ℝ (N b x) (D b.B (L b) x) = 0 := by
  have m : inner ℝ (N b x) (spinMap b x (L b x)) = 0 := spinNL h
  rw [← (rotL b).spin (by decide) h,real_inner_smul_right] at m
  exact (mul_eq_zero.mp m).resolve_left (core (plane b) h).q_ne

theorem Vanishes.neg (p : Vanishes b a) : Vanishes b (-a) :=
  fun x h => by rw [Pi.neg_apply,p x h,neg_zero]

theorem Vanishes.left {d : C} (p : Vanishes b a) : Vanishes b (d*a) :=
  fun x h => by rw [Pi.mul_apply,p x h,mul_zero]

theorem Vanishes.add {d : C} (p : Vanishes b a) (s : Vanishes b d) : Vanishes b (a+d) :=
  fun x h => by rw [Pi.add_apply,p x h,s x h,zero_add]

end
end QS.CoreZero.Elim
