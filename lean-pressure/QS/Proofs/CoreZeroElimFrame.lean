module

public import QS.Proofs.CoreZeroElimCovariant
public import QS.Proofs.CoreZeroElimAssemble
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

/-! The covectors N♭ + i L♭ and −B♭/F. The physical shear needs only three jets for its angular rate. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

def flatMap : E3 →L[ℝ] E3 →L[ℝ] ℂ :=
  ((ContinuousLinearMap.compL ℝ E3 ℝ ℂ) Complex.ofRealCLM).comp (innerSL ℝ)

def covector (X : VF) : Form := flatMap ∘ X

theorem flat_eq (v w : E3) : flatMap v w = ↑(inner ℝ v w) := rfl

theorem Rot.flat {b : Background} {X : VF} (s : Rot b 12 X) :
    Equivariant b (covector X) := by
  refine ⟨s.sm.mono fun x h => flatMap.contDiff.contDiffAt.comp x h,?_⟩
  intro u
  apply ((s.rate.dot (Sm.cnst u)).add (((loss (b := b) (Sm.cnst u)).up
    (by decide : 1 ≤ 12)).dot s.sm)).eq
  filter_upwards [s.sm] with x hx z
  simp only [fixed,lie,covector,Pi.add_apply,rc,CoreZero.dot,turned,D,Pi.sub_apply,Function.comp_apply,
    fderiv_comp x flatMap.differentiableAt (hx.differentiableAt (by simp)),
    ContinuousLinearMap.fderiv,ContinuousLinearMap.comp_apply,flat_eq,inner_sub_right]
  rw [real_inner_comm _ u, real_inner_comm _ u,skew]
  push_cast
  ring

variable (b : Background)

def T := fieldTangent b.B
def N := normal b.B
def L := binormal b.B
def speed (x : E3) := ‖b.B x‖
def sq := liftR (dot b.B b.B)
def ii : C := fun _ => Complex.I

/-- Principal normal and signed magnetic covectors. -/
def ep := covector (N b) + times ii (covector (L b))
def alpha := times (-(sq b)⁻¹) (covector b.B)

theorem rotT : Rot b 1 (T b) :=
  (rotB b).normalize fun _ h => b.fill.equilibrium.nonzero _ (b.fill.axis.1 h)

theorem rotN : Rot b 2 (N b) :=
  ((rotT b).dir (rotT b) le_rfl).normalize fun x hx =>
    norm_pos_iff.mp (b.core.curvature_pos x hx)

theorem rotL : Rot b 2 (L b) := ((rotT b).up (by decide : 1 ≤ 2)).cross (rotN b)

theorem naturalE : Equivariant b (ep b) :=
  ((rotN b).up (by decide : 2 ≤ 12)).flat.add
    (((rotL b).up (by decide : 2 ≤ 12)).flat.times Natural.i)

theorem sq_unit : UnitAt b (sq b) := by
  intro x hx
  change (↑(inner ℝ (b.B x) (b.B x)) : ℂ) ≠ 0
  rw [real_inner_self_eq_norm_sq]
  exact Complex.ofReal_ne_zero.mpr (pow_ne_zero _ (norm_ne_zero_iff.mpr
    (b.fill.equilibrium.nonzero _ (b.fill.axis.1 hx))))

theorem naturalAlpha : Equivariant b (alpha b) :=
  ((rotB b).up (by decide : 1 ≤ 12)).flat.times
    ((((rotB b).dot (rotB b)).inv (sq_unit b)).neg.up (by decide))

theorem alphaK : UnitAt b (applyTo (alpha b) b.K) := by
  intro x hx
  change -(sq b x)⁻¹ * ↑(inner ℝ (b.B x) (b.K x)) ≠ 0
  have e := (show x ∈ b.region from core_subset_positive b.fill b.core hx).2
  exact mul_ne_zero (neg_ne_zero.mpr (inv_ne_zero (sq_unit b x hx)))
    (Complex.ofReal_ne_zero.mpr (ne_of_gt e))

theorem shear_eq (x : E3) :
    shear b.B x =
    ↑(dot (N b) (D (N b) b.B) x - dot (L b) (D (L b) b.B) x) +
      Complex.I * ↑(dot (N b) (D (L b) b.B) x + dot (L b) (D (N b) b.B) x) := rfl

theorem naturalShear : Natural b 3 (shear b.B) := by
  have a := (rotB b).up (by decide : 1 ≤ 2)
  have n := (rotN b).up (by decide : 2 ≤ 3)
  have l := (rotL b).up (by decide : 2 ≤ 3)
  have r := (rotN b).dir a (by decide)
  have s := (rotL b).dir a (by decide)
  apply (((n.dot r).sub (l.dot s)).add (Natural.i.mul ((n.dot s).add (l.dot r)))).eq
  exact Eventually.of_forall fun x => by simp only [shear_eq,liftR,Pi.add_apply,Pi.sub_apply,
    Pi.mul_apply,Complex.ofReal_sub,Complex.ofReal_add]

end
end QS.CoreZero.Elim
