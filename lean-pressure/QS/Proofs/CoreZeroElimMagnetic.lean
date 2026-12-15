module

public import QS.Proofs.CoreZeroElimCommute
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

/-! The magnetic equations for the actual Cartesian variations with fixed rotation parameters. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {X : VF} {A : V}

theorem comp_move (s : VSm b A) (X : VF) (i : Fin 3) :
    Same b (act X (cn A i)) (cn (move X A) i) := by
  filter_upwards [s] with y hx z
  have h : DifferentiableAt ℝ (comp (A z) i) y :=
    (contDiffAt_euclidean.mp (hx z) i).differentiableAt (by simp)
  change fderiv ℝ (liftR (comp (A z) i)) y (X y) = ↑(fderiv ℝ (A z) y (X y) i)
  rw [dir_lift h]
  exact congrArg Complex.ofReal (fderiv_component ((hx z).differentiableAt (by simp)) i _)

def raw (b : Background) : R :=
  fun z => varu b.B b.K b.p (fitOrigin b.K z) (fitAxis b.K z)

theorem raw_eq (b : Background) : Same b (phi b) (rc (raw b)) :=
  (plane b).mono fun _ h => phi_eq b h

theorem raw_dir (b : Background) (i : Fin 3) :
    Same b (act (unit i) (phi b)) (cn (fun z => gradient (raw b z)) i) := by
  apply ((raw_eq b).dir _).trans
  filter_upwards [plane b] with x hx z
  have s : DifferentiableAt ℝ (raw b z) x :=
    (((setting b).varu_smooth _ _).contDiffAt
      ((setting b).isOpen.mem_nhds hx.1)).differentiableAt (by simp)
  change fderiv ℝ (liftR (raw b z)) x (unit i x) = ↑(gradient (raw b z) x i)
  rw [dir_lift s,fderiv_eq_inner_gradient,unit,EuclideanSpace.inner_single_right]
  simp

theorem raw_row (b : Background) : Row b 0 (rc (raw b)) := (phi_order b).eq (raw_eq b)

theorem field_left (b : Background) (i : Fin 3) :
    Row b 0 (act b.B (cn (variations b).1 i)) := by
  have p := (aLeft b (variations b)).apply (smoothB b).diff
  have a : Sm b (angularPairing b.B b.K) := (smoothB b).dot (smoothK b)
  have u : Sm b (angularPairing b.B b.K)⁻¹ :=
    (a.and (plane b)).mono fun x h => h.1.inv ((setting b).pairing_ne x h.2.1)
  have k := (raw_row b).mul (u.complex.mul ((smoothK b).coord i).complex)
  apply (((p i).add (aRight b (variations b) i)).sub k).eq
  apply Same.trans _ (comp_move (A := (variations b).1)
    ((input b).mono fun _ h z => (h z).1) b.B i).symm
  filter_upwards [plane b] with x hx z
  simp only [cn,Pi.sub_apply,Pi.add_apply,Pi.mul_apply,rc,raw,variations,move,D,
    (setting b).fderiv_varU_field _ _ hx.1,PiLp.add_apply,PiLp.sub_apply,PiLp.smul_apply,
    fixed,liftR,Pi.inv_apply,smul_eq_mul,div_eq_mul_inv]
  push_cast
  ring

theorem field_right (p : Gain15 b) (i : Fin 3) :
    Costed b 0 (act b.B (cn (variations b).2 i)) := by
  have k := (((aRight b (variations b)).apply (smoothB b).diff) i).neg
  have r := k.costed.sub (p.grad i) (k.sm (input b))
    (((phi_order b).sm (input b)).dir (Sm.unit i))
  apply r.eq
  apply Same.trans _ (comp_move (A := (variations b).2)
    ((input b).mono fun _ h z => (h z).2) b.B i).symm
  filter_upwards [plane b,raw_dir b i] with x hx dx z
  simp only [Pi.sub_apply,Pi.neg_apply,dx z,cn,raw,variations,move,D,
    (setting b).fderiv_varV_field _ _ hx.1,PiLp.sub_apply,PiLp.neg_apply]
  push_cast
  rfl

end
end QS.CoreZero.Elim
