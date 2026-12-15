module

public import QS.Proofs.CoreZeroElimShear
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

/-! The four actual scalar variables. The normal pressure force and its square divided by F are units independent of the fit. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable (b : Background)

def grad := D b.B b.B
def c := liftR (dot (grad b) (N b))
def pivot := c b * (c b * (sq b)⁻¹)
def phi := rc fun z => dot (grad b) ((variations b).1 z)
def psi := rc fun z => dot (L b) ((variations b).1 z)
def eta := rc fun z => dot (L b) ((variations b).2 z)

theorem rotGrad : Rot b 2 (grad b) := (rotB b).dir (rotB b) le_rfl
theorem nc : Natural b 2 (c b) := (rotGrad b).dot (rotN b)
theorem nsq : Natural b 1 (sq b) := (rotB b).dot (rotB b)
theorem npivot : Natural b 2 (pivot b) :=
  (nc b).mul ((nc b).mul (((nsq b).inv (sq_unit b)).up (by decide)))

theorem phi_order : Row b 0 (phi b) := (aLeft b (variations b)).dot (rotGrad b).sm
theorem psi_order : Row b 0 (psi b) := (aLeft b (variations b)).dot (rotL b).sm
theorem eta_order : Row b 0 (eta b) := (aRight b (variations b)).dot (rotL b).sm

theorem setting : Setting b.region b.B b.K b.p := setting_of_coreData b.fill b.core

theorem phi_eq {x : E3} (s : Plane b x) (z : E3) :
    phi b z x = ↑(varu b.B b.K b.p (fitOrigin b.K z) (fitAxis b.K z) x) := by
  simp only [phi,rc,dot,grad,D,(setting b).field_accel s.1,varu,fderiv_eq_inner_gradient]
  rfl

theorem bend_eq {x : E3} (s : Plane b x) (w : E3) (e : inner ℝ w (b.B x) = 0) :
    inner ℝ (fieldCurvature b.B x) w =
      (strengthSq b.B x)⁻¹ * inner ℝ (grad b x) w := by
  rw [Axial.fieldCurvature_eq_general ((setting b).dB s.1)
    (b.fill.equilibrium.nonzero _ s.1.1),inner_sub_left,real_inner_smul_left,
    real_inner_smul_left,real_inner_comm w (b.B x),e,mul_zero,sub_zero]
  rfl

theorem c_unit : UnitAt b (c b) := by
  intro x hx
  have s := core (plane b) hx
  have e := bend_eq b s _ s.NB
  have y : fieldCurvature b.B x = ‖fieldCurvature b.B x‖ • N b x :=
    (smul_inv_smul₀ (norm_ne_zero_iff.mpr s.2) _).symm
  conv_lhs at e => rw [y,real_inner_smul_left,s.NN,mul_one]
  exact Complex.ofReal_ne_zero.mpr (right_ne_zero_of_mul
    (e ▸ norm_ne_zero_iff.mpr s.2 : (strengthSq b.B x)⁻¹ * inner ℝ (grad b x) (N b x) ≠ 0))

theorem pivot_unit : UnitAt b (pivot b) :=
  (c_unit b).mul ((c_unit b).mul (sq_unit b).inv)

end
end QS.CoreZero.Elim
