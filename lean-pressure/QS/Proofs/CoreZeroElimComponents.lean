module

public import QS.Proofs.CoreZeroElimScalars
public import QS.Proofs.CoreZeroElimLinear
import QS.Proofs.CoreVariationSecond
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

/-! The component relations in the physical frame with an unnormalized longitudinal direction. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable (b : Background)

def left := (variations b).1
def right := (variations b).2
def dotF (A : V) (X : VF) := rc fun z => dot X (A z)
def pair := liftR (dot b.B b.K)
def proj (X Y : VF) := liftR (dot X Y)
def stretchB (X Y : VF) := proj Y (D X b.B)
def p₁ := -(sq b)⁻¹ * (stretchB b (N b) b.B * (c b)⁻¹)
def p₂ := -(sq b)⁻¹ * stretchB b (L b) b.B
def tangent := fixed (p₁ b)*phi b + fixed (p₂ b)*psi b

theorem leftVSm : VSm b (left b) := (input b).mono fun _ h z => (h z).1
theorem rightVSm : VSm b (right b) := (input b).mono fun _ h z => (h z).2

theorem naturalPair : Natural b 1 (pair b) := (rotB b).dot (rotK b)
theorem unitPair : UnitAt b (pair b) := fun _ h =>
  Complex.ofReal_ne_zero.mpr ((setting b).pairing_ne _ (core (plane b) h).1)

theorem naturalP₁ : Natural b 3 (p₁ b) :=
  (((nsq b).inv (sq_unit b)).neg.up (by decide)).mul
    ((((rotB b).up (by decide : 1 ≤ 3)).dot
      ((rotN b).dir ((rotB b).up (by decide)) (by decide))).mul
        (((nc b).inv (c_unit b)).up (by decide)))
theorem naturalP₂ : Natural b 3 (p₂ b) :=
  (((nsq b).inv (sq_unit b)).neg.up (by decide)).mul
    (((rotB b).up (by decide : 1 ≤ 3)).dot
      ((rotL b).dir ((rotB b).up (by decide)) (by decide)))

theorem linTang : Lin b 3 0 (tangent b) :=
  ((Lin.var .u).mul (naturalP₁ b)).add ((Lin.var .z).mul (naturalP₂ b))

theorem v_same : Same b b.projected (dotF (right b) (N b)) :=
  Eventually.of_forall fun _ _ => congrArg Complex.ofReal (real_inner_comm _ _)

variable {b} {x : E3}

theorem Plane.expand (s : Plane b x) (v : E3) :
    v = ((inner ℝ v (b.B x)) * (inner ℝ (b.B x) (b.B x))⁻¹) • b.B x +
      inner ℝ v (N b x) • N b x + inner ℝ v (L b x) • L b x := by
  have h := s.resolve v
  rw [← s.speedT,real_inner_smul_right,real_inner_smul_left,real_inner_smul_right,s.TT,
    mul_one,smul_smul]
  have a := speed_ne s
  rw [show speed b x * inner ℝ v (T b x) * (speed b x * speed b x)⁻¹ * speed b x =
    inner ℝ v (T b x) by field_simp]
  exact h

theorem Plane.gradL (s : Plane b x) : inner ℝ (grad b x) (L b x) = 0 := by
  have e := bend_eq b s _ s.LB
  have t : fieldCurvature b.B x = ‖fieldCurvature b.B x‖ • N b x :=
    (smul_inv_smul₀ (norm_ne_zero_iff.mpr s.2) _).symm
  conv_lhs at e => rw [t,real_inner_smul_left,real_inner_comm,show inner ℝ (L b x) (N b x) = 0
    from inner_cross_self_right _ _,mul_zero]
  exact (mul_eq_zero.mp e.symm).resolve_left (inv_ne_zero
    (show strengthSq b.B x ≠ 0 from pow_ne_zero _ (speed_ne s)))

theorem Plane.left_eq (s : Plane b x) (z : E3) :
    left b z x = inner ℝ (N b x) (left b z x) • N b x +
      inner ℝ (L b x) (left b z x) • L b x := by
  have e : inner ℝ (b.B x) (left b z x) = 0 := (setting b).inner_field_varU _ _ s.1
  have h := s.expand (left b z x)
  rw [real_inner_comm _ (left b z x),e,zero_mul,zero_smul,zero_add,
    real_inner_comm _ (left b z x),real_inner_comm _ (left b z x)] at h
  exact h

theorem un_eq (b : Background) :
    Same b (dotF (left b) (N b)) (fixed (c b)⁻¹*phi b) := by
  filter_upwards [plane b,(c_unit b).near (nc b).sm] with x hx cx z
  change (↑(inner ℝ (N b x) (left b z x)) : ℂ) =
    (c b x)⁻¹ * ↑(inner ℝ (grad b x) (left b z x))
  conv_rhs => rw [hx.left_eq,inner_add_right,real_inner_smul_right,real_inner_smul_right,hx.gradL,
    mul_zero,add_zero,Complex.ofReal_mul]
  rw [mul_comm (↑(inner ℝ (N b x) (left b z x)) : ℂ)]
  exact (inv_mul_cancel_left₀ cx _).symm

end
end QS.CoreZero.Elim
